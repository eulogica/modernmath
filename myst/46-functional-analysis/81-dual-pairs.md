(sec-dual-pairs)=
# Duality of locally convex spaces

The Hahn–Banach theorems give a locally convex space enough continuous linear
functionals to extend functionals from subspaces, to separate convex sets and, in the
Hausdorff case, to separate points. Pairing a space with its dual leads to the weak
topologies and to polars, with the bipolar theorem, the Banach–Alaoglu theorem and Mazur's
theorem on convex sets.

The conventions are those of [](#sec-locally-convex-spaces): topological vector
spaces need not be Hausdorff, and the scalar field $\mathbb{F}$ is $\mathbb{R}$ or
$\mathbb{C}$. For normed spaces, the weak topologies and several results of this entry are
treated in [](#sec-hahn-banach) and [](#sec-weak-topologies).

This entry contains the dual of a topological vector space
({prf:ref}`def-topological-dual`); the Hahn–Banach extension theorem for locally
convex spaces ({prf:ref}`thm-locally-convex-hahn-banach`) and the separation of points
in Hausdorff ones ({prf:ref}`cor-separating-dual`); the separation of convex sets
({prf:ref}`thm-locally-convex-separation` and
{prf:ref}`cor-absolutely-convex-separation`); pairings and their weak topologies
({prf:ref}`def-dual-pair` and {prf:ref}`prop-weak-topology`), with the
description of their continuous linear functionals ({prf:ref}`lem-span-functionals` and
{prf:ref}`thm-weak-dual-representation`); polars ({prf:ref}`def-polar` and
{prf:ref}`prop-polar-properties`) and the bipolar theorem
({prf:ref}`thm-bipolar`); the Banach–Alaoglu theorem for topological vector spaces
({prf:ref}`thm-tvs-banach-alaoglu`); and Mazur's theorem
({prf:ref}`thm-locally-convex-mazur` and {prf:ref}`cor-weak-convex-combinations`).
Its statements are formalised in Mathlib and in Tau Ceti, in the files named in the
formalisation note at the end of the entry.

:::{prf:definition} Dual of a topological vector space
:label: def-topological-dual

The *dual* $E^*$ of a topological vector space $E$ over $\mathbb{F}$ is the vector
space of continuous linear functionals $f\colon E\to\mathbb{F}$
(Section 3.1 of {cite}`Rudin1991`; Definition 3.13 of {cite}`Osborne2014`). The dual *separates the points* of $E$ if for every $x\neq0$ in $E$ there is $f\in E^*$ with $f(x)\neq0$. For a
normed space $E$ this is the dual of [](#sec-hahn-banach).
:::

:::{prf:theorem} Hahn–Banach extension theorem
:label: thm-locally-convex-hahn-banach

Let $E$ be a topological vector space over $\mathbb{F}$ and $M$ a linear subspace of $E$.

1. If $p$ is a continuous seminorm on $E$ and $g\colon M\to\mathbb{F}$ is linear with
   $|g(x)|\leq p(x)$ for $x\in M$, there is $f\in E^*$ extending $g$ with $|f(x)|\leq p(x)$ for
   all $x\in E$.
1. If $E$ is locally convex, every continuous linear functional on $M$, with the subspace
   topology, extends to an element of $E^*$.

Rudin proves the algebraic part of (1), without continuity (Theorem 3.3 of {cite}`Rudin1991`), and
Osborne proves (1) for real spaces and gauges (Theorem 3.9 of {cite}`Osborne2014`). Osborne
proves (2) (Proposition 3.16 of {cite}`Osborne2014`), and Rudin proves it for spaces whose points
are closed (Theorem 3.6 of {cite}`Rudin1991`).
:::

:::{prf:proof}
(1) In the real case, {prf:ref}`thm-hahn-banach-sublinear` extends $g$ to a linear $f$ with
$f\leq p$, and then $-f(x)=f(-x)\leq p(x)$, so $|f|\leq p$. In the complex case, extend $\operatorname{Re}g$ in this way
to a real linear functional $h$ with $|h|\leq p$ and put $f(x)=h(x)-ih(ix)$; then $f$ is
complex linear and extends $g$, and if $f(x)=e^{i\theta}|f(x)|$, then
$|f(x)|=f(e^{-i\theta}x)=h(e^{-i\theta}x)\leq p(x)$ (proof of Theorem 3.3 of {cite}`Rudin1991`). In
both cases $|f|\leq p$ with $p$ continuous, so $f$ is continuous by
{prf:ref}`prop-seminorm-continuity`(2). (2) Let $g$ be continuous on $M$. The set
$\{x\in M:|g(x)|<1\}$ is a neighbourhood of $0$ in $M$, so by
{prf:ref}`thm-locally-convex-seminorms` it contains $M\cap B_p(0,r)$ for a continuous
seminorm $p$ on $E$ and some $r>0$. As in the proof of
{prf:ref}`prop-seminorm-continuity`(3), $|g|\leq(2/r)p$ on $M$, and (1) applies to the
continuous seminorm $(2/r)p$ (proof of Proposition 3.16 of {cite}`Osborne2014`).
:::

:::{prf:corollary} Separation of points
:label: cor-separating-dual

If $E$ is a Hausdorff locally convex space over $\mathbb{F}$, then $E^*$ separates the points
of $E$ (Corollary 3.17 of {cite}`Osborne2014`; Corollary 3.3.11 of {cite}`Davidson2025`).
:::

:::{prf:proof}
Let $x\neq0$. The topology of $E$ is defined by its continuous seminorms
({prf:ref}`thm-locally-convex-seminorms`), a separating family by
{prf:ref}`prop-seminorm-hausdorff`, so $p(x)>0$ for some continuous seminorm $p$. The
functional $g(tx)=tp(x)$ on $M=\mathbb{F}x$ satisfies $|g(tx)|=p(tx)$, and by
{prf:ref}`thm-locally-convex-hahn-banach`(1) it extends to some $f\in E^*$; then
$f(x)=p(x)\neq0$. Osborne extends a functional from the span of two points instead
(proof of Corollary 3.17 of {cite}`Osborne2014`).
:::

:::{prf:theorem} Separation of convex sets
:label: thm-locally-convex-separation

Let $E$ be a topological vector space over $\mathbb{F}$ and let $A,B\subseteq E$ be disjoint
non-empty convex sets.

1. If $A$ is open, there are $f\in E^*$ and $\alpha\in\mathbb{R}$ with
   $\operatorname{Re}f(a)<\alpha\leq\operatorname{Re}f(b)$ for all $a\in A$ and $b\in B$.
1. If $E$ is locally convex, $A$ is compact and $B$ is closed, there are $f\in E^*$ and
   $\alpha<\beta$ in $\mathbb{R}$ with $\operatorname{Re}f(a)<\alpha$ and
   $\operatorname{Re}f(b)>\beta$ for all $a\in A$ and $b\in B$.
1. If $E$ is locally convex, every closed convex subset $C$ of $E$ is the intersection of
   the closed half-spaces $\{x:\operatorname{Re}f(x)\leq c\}$, with $f\in E^*$ and
   $c\in\mathbb{R}$, that contain $C$.

Rudin proves (1) and (2) for spaces whose points are closed
(Theorem 3.4 of {cite}`Rudin1991`); Osborne proves (2) with a real functional, for real spaces
(Proposition 3.12 of {cite}`Osborne2014`); and Davidson proves (1), (2) and (3), the last for
closed convex hulls, in Hausdorff locally convex spaces (Theorem 3.3.6 and Corollaries 3.3.9 and 3.3.12 of {cite}`Davidson2025`).
:::

:::{prf:proof}
It suffices to treat real spaces: if $E$ is complex and $h$ is a continuous real linear
functional that separates as required, then $f(x)=h(x)-ih(ix)$ lies in $E^*$ and
$\operatorname{Re}f=h$. (1) Choose $a_0\in A$ and $b_0\in B$, and put $x_0=b_0-a_0$ and
$C=A-B+x_0$. Then $C$ is an open convex neighbourhood of $0$, and $x_0\notin C$ because $A$ and
$B$ are disjoint. By {prf:ref}`prop-minkowski-functionals`
and {prf:ref}`prop-minkowski-functional-continuity` the Minkowski functional $g_C$ is sublinear,
continuous and $C=\{g_C<1\}$, so $g_C(x_0)\geq1$. The functional $tx_0\mapsto t$ on
$\mathbb{R}x_0$ is dominated by $g_C$, and {prf:ref}`thm-hahn-banach-sublinear` extends it
to a linear $h$ with $h\leq g_C$. Then $|h(x)|\leq\max(g_C(x),g_C(-x))$, so $h$ is continuous
at $0$ and hence continuous. For $a\in A$ and $b\in B$, $h(a)-h(b)+1=h(a-b+x_0)<1$, so
$h(a)<h(b)$. If $h(v)=1$ and $a\in A$, then $a+tv\in A$ for small $|t|$, as $A$ is open; so $h(A)$ is
open, and $\alpha=\sup h(A)$ satisfies $h(a)<\alpha\leq h(b)$ for $a\in A$ and $b\in B$
(proof of Theorem 3.4 of {cite}`Rudin1991`). (2) For every $x\in A$
there is a neighbourhood $V_x$ of $0$ with $(x+V_x+V_x)\cap B=\emptyset$, since the
complement of $B$ is open and addition is continuous. Finitely many sets $x_i+V_{x_i}$ cover
$A$, and by {prf:ref}`prop-locally-convex-bases` there is an open convex neighbourhood
$V$ of $0$ inside every $V_{x_i}$. Then $A+V$ is open, convex, contains $A$ and is disjoint
from $B$, and (1) gives $h$ and $\gamma$ with $h<\gamma$ on $A+V$ and $h\geq\gamma$ on $B$.
The continuous function $h$ attains its maximum $m$ on the compact set $A$, and $m<\gamma$;
any $\alpha<\beta$ in the interval $(m,\gamma)$ will do. (3) Each such half-space contains $C$. If $x_0\notin C$, apply (2)
to $\{x_0\}$ and $C$ (or, if $C=\emptyset$, take $f=0$ and $c=-1$): there is $f$ with
$\operatorname{Re}f(x_0)<\alpha<\beta<\operatorname{Re}f$ on $C$, and the half-space
$\{\operatorname{Re}(-f)\leq-\beta\}$ contains $C$ but not $x_0$.
:::

:::{prf:corollary} Separation from absolutely convex sets
:label: cor-absolutely-convex-separation

Let $E$ be a locally convex space over $\mathbb{F}$, $B\subseteq E$ a non-empty closed
absolutely convex set and $x_0\in E\setminus B$. There is $f\in E^*$ with $|f(x)|\leq1$ for
$x\in B$ and $\operatorname{Re}f(x_0)>1$; in particular $|f(x_0)|>1$
(Corollary 3.15 of {cite}`Osborne2014`).
:::

:::{prf:proof}
By {prf:ref}`thm-locally-convex-separation`(2) applied to $\{x_0\}$ and $B$, and a change of
sign, there are $g\in E^*$ and $\gamma\in\mathbb{R}$ with
$\operatorname{Re}g(x)<\gamma<\operatorname{Re}g(x_0)$ for $x\in B$. Since $0\in B$
({prf:ref}`prop-balanced-sets`(2)), $\gamma>0$; put $f=\gamma^{-1}g$. For $x\in B$
choose $c$ with $|c|=1$ and $cf(x)=|f(x)|$; then $cx\in B$, as $B$ is balanced, and
$|f(x)|=\operatorname{Re}f(cx)<1$ (proof of Corollary 3.15 of {cite}`Osborne2014`).
:::

:::{prf:definition} Pairings and weak topologies
:label: def-dual-pair

A *pairing* of vector spaces $E$ and $F$ over $\mathbb{F}$ is a bilinear map
$\langle\cdot,\cdot\rangle\colon E\times F\to\mathbb{F}$. It *separates the points* of
$E$ if for every $x\neq0$ in $E$ there is $y\in F$ with $\langle x,y\rangle\neq0$, and
similarly for $F$. The *weak topology* $\sigma(E,F)$ is the coarsest topology on $E$ for
which every map $x\mapsto\langle x,y\rangle$, $y\in F$, is continuous, and $\sigma(F,E)$ is
defined in the same way (Section 3.8 of {cite}`Rudin1991`; Examples 3.1.4(2) of {cite}`Davidson2025`). For a topological vector space $E$ with the pairing
$\langle x,f\rangle=f(x)$ of $E$ and $E^*$, the topology $\sigma(E,E^*)$ is the *weak topology* of $E$, and $\sigma(E^*,E)$ is the *weak\* topology* of $E^*$
(Sections 3.11 and 3.14 of {cite}`Rudin1991`; Section 3.6 of {cite}`Osborne2014`); Rudin defines the
weak topology when $E^*$ separates the points of $E$, and Osborne defines both topologies by
polars of finite sets. For normed spaces these are the weak and weak\* topologies of
[](#sec-weak-topologies); compare {prf:ref}`def-weak-topology`
and {prf:ref}`def-weak-star-topology`.
:::

:::{prf:proposition} Weak topologies
:label: prop-weak-topology

Let $\langle\cdot,\cdot\rangle$ be a pairing of vector spaces $E$ and $F$ over $\mathbb{F}$.

1. $\sigma(E,F)$ is the topology defined by the seminorms $x\mapsto|\langle x,y\rangle|$,
   $y\in F$. In particular $E$ with $\sigma(E,F)$ is a locally convex space, and the sets
   $\{x:|\langle x-x_0,y_i\rangle|<\varepsilon,\ i=1,\dots,n\}$, with $y_1,\dots,y_n\in F$ and
   $\varepsilon>0$, form a base of neighbourhoods of $x_0$.
1. A net $(x_\lambda)$ converges to $x$ in $\sigma(E,F)$ if and only if
   $\langle x_\lambda,y\rangle\to\langle x,y\rangle$ for every $y\in F$.
1. A map $g$ from a topological space to $E$ with $\sigma(E,F)$ is continuous if and only
   if every map $z\mapsto\langle g(z),y\rangle$, $y\in F$, is continuous.
1. $\sigma(E,F)$ is Hausdorff if and only if the pairing separates the points of $E$.

In particular, the weak\* topology of the dual of a topological vector space is Hausdorff, and
the weak topology of a topological vector space $E$ is coarser than its topology. Rudin proves
(1) and (4) when $F$ is a space of linear functionals on $E$ that separates points
(Theorem 3.10 of {cite}`Rudin1991`), and Davidson proves (1) and (3) for a subspace of the dual of
a Banach space that separates points (Examples 3.1.4(2) of {cite}`Davidson2025`). Schaefer
notes (4) when $F$ is a space of linear functionals on $E$ (Chapter II, §5 of {cite}`Schaefer1966`).
:::

:::{prf:proof}
(1) Write $p_y(x)=|\langle x,y\rangle|$, a seminorm. Each ball $B_{p_G}(x_0,r)$, with $G$
finite, is a finite intersection of preimages of open discs under maps
$x\mapsto\langle x,y\rangle$, so it is open in $\sigma(E,F)$; conversely each map
$x\mapsto\langle x,y\rangle$ is continuous for the seminorm topology, as
$|\langle x,y\rangle-\langle x_0,y\rangle|=p_y(x-x_0)$. So the two topologies coincide, and
{prf:ref}`prop-seminorm-topology`(1) and (5) gives the rest of (1). (2) is
{prf:ref}`prop-seminorm-topology`(3). (3) A map into a space with the coarsest topology
making given maps continuous is continuous if and only if its composites with these maps are
continuous, since their preimages of open sets form a subbase. (4) is
{prf:ref}`prop-seminorm-hausdorff`, as the family $(p_y)$ is separating exactly when the
pairing separates the points of $E$. The pairing of $E^*$ and $E$ separates the points of
$E^*$ by definition, and each $f\in E^*$ is continuous on $E$, so $\sigma(E,E^*)$ is coarser
than the topology of $E$ (proof of Theorem 3.10 of {cite}`Rudin1991`).
:::

:::{prf:lemma} Linear combinations of functionals
:label: lem-span-functionals

Let $f,f_1,\dots,f_n$ be linear functionals on a vector space $E$ over $\mathbb{F}$. The
following are equivalent:

1. $f=c_1f_1+\cdots+c_nf_n$ for some $c_1,\dots,c_n\in\mathbb{F}$;
1. there is $C\geq0$ with $|f(x)|\leq C\max_i|f_i(x)|$ for every $x\in E$;
1. $f(x)=0$ whenever $f_1(x)=\cdots=f_n(x)=0$.

(Lemma 3.9 of {cite}`Rudin1991`; Lemma 3.22 of {cite}`Osborne2014`; Lemma 3.1.7 of {cite}`Davidson2025`).
:::

:::{prf:proof}
(1) implies (2) with $C=\sum_i|c_i|$, and (2) implies (3). Assume (3), and let
$\pi(x)=(f_1(x),\dots,f_n(x))\in\mathbb{F}^n$. If $\pi(x)=\pi(x')$, then $f(x)=f(x')$, so
$f=\varphi\circ\pi$ for a linear functional $\varphi$ on $\pi(E)$. Extending $\varphi$ to a
linear functional $\sum_ic_it_i$ on $\mathbb{F}^n$ gives $f=\sum_ic_if_i$
(proof of Lemma 3.9 of {cite}`Rudin1991`).
:::

:::{prf:theorem} Continuous functionals for weak topologies
:label: thm-weak-dual-representation

Let $\langle\cdot,\cdot\rangle$ be a pairing of vector spaces $E$ and $F$ over $\mathbb{F}$.
The continuous linear functionals on $E$ with $\sigma(E,F)$ are exactly the maps
$x\mapsto\langle x,y\rangle$ with $y\in F$, and if the pairing separates the points of $F$,
then $y$ is unique. In particular, for a topological vector space $E$, the dual of $E$ with
its weak topology is $E^*$, and every continuous linear functional on $E^*$ with the weak\*
topology is the evaluation $f\mapsto f(x)$ at some $x\in E$, unique if $E^*$ separates the
points of $E$ (Corollary 3.23 of {cite}`Osborne2014`; Theorem 3.10 and Section 3.14 of {cite}`Rudin1991`; Corollary 3.1.8 of {cite}`Davidson2025`). Schaefer proves the first assertion for pairings that
separate the points of both spaces (Chapter IV, §1, 1.2 of {cite}`Schaefer1966`).
:::

:::{prf:proof}
The maps $x\mapsto\langle x,y\rangle$ are continuous by definition. Let $\varphi$ be a
continuous linear functional on $E$ with $\sigma(E,F)$. Then $|\varphi|$ is a continuous
seminorm, so by {prf:ref}`prop-weak-topology`(1) and {prf:ref}`prop-seminorm-continuity`(3)
there are $y_1,\dots,y_n\in F$ and $C\geq0$ with
$|\varphi(x)|\leq C\max_i|\langle x,y_i\rangle|$. By {prf:ref}`lem-span-functionals`,
$\varphi=\sum_ic_i\langle\cdot,y_i\rangle=\langle\cdot,\sum_ic_iy_i\rangle$. If
$\langle\cdot,y\rangle=\langle\cdot,y'\rangle$ and the pairing separates the points of $F$, then
$y=y'$. For the last assertions, apply this to the pairing of $E$ and $E^*$, which separates the
points of $E^*$, and to the pairing of $E^*$ and $E$, which separates the points of $E$ when
$E^*$ does (proof of Corollary 3.23 of {cite}`Osborne2014`).
:::

:::{prf:definition} Polars
:label: def-polar

Let $\langle\cdot,\cdot\rangle$ be a pairing of vector spaces $E$ and $F$ over $\mathbb{F}$.
The *polar* of a set $A\subseteq E$ is
$$
A^\circ=\{y\in F:|\langle x,y\rangle|\leq1\text{ for every }x\in A\},
$$
and the polar $D^\circ\subseteq E$ of a set $D\subseteq F$ is defined in the same way. For a
topological vector space $E$ and the pairing of $E$ and $E^*$, the polar of $A\subseteq E$ is a
subset of $E^*$, and the polar of $D\subseteq E^*$ is a subset of $E$; the set $A^{\circ\circ}$
is the *bipolar* of $A$ (Definition 3.18 of {cite}`Osborne2014`). Robertson and Robertson define polars and bipolars for pairings that separate the points of
both spaces (Chapter II, §4 of {cite}`RobertsonRobertson1973`). For such pairings, Schaefer calls $A^\circ$ the
*absolute polar* of $A$, and calls the polar of $A$ the set of all $y\in F$ with
$\operatorname{Re}\langle x,y\rangle\leq1$ for every $x\in A$, which is the same set when $A$ is
balanced (Chapter IV, §1 of {cite}`Schaefer1966`).
:::

:::{prf:proposition} Properties of polars
:label: prop-polar-properties

Let $\langle\cdot,\cdot\rangle$ be a pairing of vector spaces $E$ and $F$ over $\mathbb{F}$,
and let $A,A_i\subseteq E$.

1. $A\subseteq A^{\circ\circ}$, and $A^{\circ\circ\circ}=A^\circ$.
1. If $A_1\subseteq A_2$, then $A_2^\circ\subseteq A_1^\circ$, and
   $(\bigcup_iA_i)^\circ=\bigcap_iA_i^\circ$.
1. $A^\circ$ is absolutely convex, contains $0$ and is closed for $\sigma(F,E)$.
1. $\emptyset^\circ=\{0\}^\circ=F$; if $A$ is a linear subspace, $A^\circ=\{y\in
   F:\langle x,y\rangle=0\text{ for every }x\in A\}$; and if the pairing separates the points of
   $F$, then $E^\circ=\{0\}$.

(Proposition 3.19 and Theorem 3.20(g) of {cite}`Osborne2014`). For pairings that separate the points of both spaces, Robertson and Robertson prove
(2), that $A^\circ$ is absolutely convex and $\sigma(F,E)$-closed, $A\subseteq A^{\circ\circ}$
and the description of $A^\circ$ for a linear subspace $A$
(Chapter II, §4, Proposition 9 and the remarks after it of {cite}`RobertsonRobertson1973`), and $A^{\circ\circ\circ}=A^\circ$
(Chapter II, §4, Corollary 2 to Theorem 4 of {cite}`RobertsonRobertson1973`). For such pairings and balanced $A$, whose
polar is the same in his sense, Schaefer states (3) (Chapter IV, §1, 1.4 of {cite}`Schaefer1966`).
:::

:::{prf:proof}
(1) If $x\in A$, then $|\langle x,y\rangle|\leq1$ for every $y\in A^\circ$, so $x\in
A^{\circ\circ}$. By (2) applied to $A\subseteq A^{\circ\circ}$, $A^{\circ\circ\circ}\subseteq
A^\circ$, and $A^\circ\subseteq(A^\circ)^{\circ\circ}$ by the first part. (2) follows from the
definition. (3) $A^\circ=\bigcap_{x\in A}\{y:|\langle x,y\rangle|\leq1\}$, an intersection of
preimages of the closed unit disc under the $\sigma(F,E)$-continuous linear maps
$y\mapsto\langle x,y\rangle$; each such preimage is closed, convex, balanced and contains $0$.
(4) The first part is clear. If $A$ is a subspace and $y\in A^\circ$, then
$|t\langle x,y\rangle|=|\langle tx,y\rangle|\leq1$ for all $t\in\mathbb{F}$ and $x\in A$, so
$\langle x,y\rangle=0$. Taking $A=E$ gives the last part
(proof of Proposition 3.19 of {cite}`Osborne2014`).
:::

:::{prf:theorem} Bipolar theorem
:label: thm-bipolar

Let $E$ be a locally convex space over $\mathbb{F}$ and $A\subseteq E$. For the pairing of $E$
and $E^*$, the bipolar $A^{\circ\circ}$ is the closed absolutely convex hull of
$A\cup\{0\}$, the smallest closed absolutely convex set containing $A$ and $0$. In particular,
$B^{\circ\circ}=B$ for every non-empty closed absolutely convex set $B\subseteq E$
(Theorem 3.20(a) and (b) of {cite}`Osborne2014`). Robertson and Robertson prove it for Hausdorff $E$ and non-empty $A$
(Chapter II, §4, Corollary 1 to Theorem 4 of {cite}`RobertsonRobertson1973`). Meise and Vogt prove that
$A^{\circ\circ}$ is the closure of $A$ for Hausdorff $E$ and non-empty absolutely convex $A$
(Theorem 22.13 of {cite}`MeiseVogt1997`). Schaefer proves the theorem for his polars, defined with
$\operatorname{Re}\langle x,y\rangle\leq1$: for a pairing of $E$ and $F$ that separates the points
of both spaces, the bipolar of $A$ is then the $\sigma(E,F)$-closed convex hull of $A\cup\{0\}$
(Chapter IV, §1, Theorem 1.5 of {cite}`Schaefer1966`).
:::

:::{prf:proof}
Let $H$ be the closed absolutely convex hull of $A\cup\{0\}$. By
{prf:ref}`prop-polar-properties`, $A^{\circ\circ}$ contains $A$ and $0$, is absolutely
convex and is closed for $\sigma(E,E^*)$, hence closed in $E$, by
{prf:ref}`prop-weak-topology`; so $H\subseteq A^{\circ\circ}$. If $x_0\notin H$,
{prf:ref}`cor-absolutely-convex-separation` gives $f\in E^*$ with $|f|\leq1$ on $H$,
so $f\in A^\circ$, and $|f(x_0)|>1$, so $x_0\notin A^{\circ\circ}$. If $B$ is non-empty,
closed and absolutely convex, it contains $0$ and is its own closed absolutely convex hull
(proof of Theorem 3.20 of {cite}`Osborne2014`).
:::

:::{prf:theorem} Banach–Alaoglu theorem
:label: thm-tvs-banach-alaoglu

Let $E$ be a topological vector space over $\mathbb{F}$ and $U$ a neighbourhood of $0$ in $E$.
The polar $U^\circ=\{f\in E^*:|f(x)|\leq1\text{ for every }x\in U\}$ is compact in the weak\*
topology. Rudin proves this for spaces whose points are closed (Theorem 3.15 of {cite}`Rudin1991`),
and Osborne for locally convex spaces (Theorem 3.26 of {cite}`Osborne2014`).
:::

:::{prf:proof}
Since $U$ is absorbent ({prf:ref}`prop-balanced-sets`(4)), every $x\in E$ lies in
$\gamma(x)U$ for some $\gamma(x)>0$, so $|f(x)|\leq\gamma(x)$ for $f\in U^\circ$. Let
$P=\prod_{x\in E}\{z\in\mathbb{F}:|z|\leq\gamma(x)\}$, compact by Tychonoff's theorem. By
{prf:ref}`prop-weak-topology`(2), the map $f\mapsto(f(x))_{x\in E}$ is a homeomorphism of
$U^\circ$, with the weak\* topology, onto its image in $P$. This image is the set of $z\in P$
that are linear, $z_{ax+by}=az_x+bz_y$, and satisfy $|z_x|\leq1$ for $x\in U$, because a linear
functional bounded on the neighbourhood $U$ is continuous
({prf:ref}`prop-bounded-continuity`(2)). These conditions are closed, so the image is a
closed subset of $P$, hence compact (proof of Theorem 3.15 of {cite}`Rudin1991`).
:::

:::{prf:theorem} Mazur's theorem
:label: thm-locally-convex-mazur

Let $E$ be a locally convex space over $\mathbb{F}$ and $C\subseteq E$ a convex set. The
closure of $C$ in the weak topology $\sigma(E,E^*)$ is its closure in $E$. In particular, a
convex subset of $E$ is weakly closed if and only if it is closed
(Theorem 3.12 of {cite}`Rudin1991`; Theorem 3.29 of {cite}`Osborne2014`). Rudin treats spaces whose
points are closed.
:::

:::{prf:proof}
The weak topology is coarser ({prf:ref}`prop-weak-topology`), so the closure of $C$ lies
in its weak closure. If $x_0$ is not in the closure $\bar C$ of $C$, which is convex
(Proposition 2.13 of {cite}`Osborne2014`), and $C\neq\emptyset$,
{prf:ref}`thm-locally-convex-separation`(2) gives $f\in E^*$ and $\alpha$ with
$\operatorname{Re}f(x_0)<\alpha<\operatorname{Re}f(x)$ for $x\in\bar C$. The set
$\{x:\operatorname{Re}f(x)<\alpha\}$ is a weak neighbourhood of $x_0$ disjoint from $C$, so
$x_0$ is not in the weak closure of $C$ (proof of Theorem 3.12 of {cite}`Rudin1991`).
:::

:::{prf:corollary} Convex combinations of weakly convergent sequences
:label: cor-weak-convex-combinations

Let $E$ be a locally convex space over $\mathbb{F}$ and let $(x_n)$ be a sequence in $E$ that
converges to $x$ in the weak topology. If $x$ has a countable base of neighbourhoods in $E$, for
instance if $E$ is metrizable, there is a sequence $(y_k)$ converging to $x$ in $E$ such that
each $y_k$ is a convex combination of finitely many $x_n$. Rudin proves this for metrizable
spaces (Theorem 3.13 of {cite}`Rudin1991`).
:::

:::{prf:proof}
Let $C$ be the convex hull of $\{x_n:n\geq1\}$. Then $x$ lies in the weak closure of $C$, which
is its closure in $E$ by {prf:ref}`thm-locally-convex-mazur`. If $(V_k)$ is a decreasing
countable base of neighbourhoods of $x$, choose $y_k\in C\cap V_k$; then $y_k\to x$
(proof of Theorem 3.13 of {cite}`Rudin1991`).
:::

% formalisation-note

The formalisation links in this entry point to Mathlib, including the files
`HahnBanach.lean` (by Yongxi Lin), `Separation.lean` (by Bhavik Mehta and
Yaël Dillies), `Polar.lean` (by Moritz Doll and Kalle Kytölä),
`WeakDual.lean` (by Moritz Doll) and `WeakSpace.lean` (by Jireh Loreaux) of the
directory `Mathlib/Analysis/LocallyConvex`, and `WeakBilin.lean` (by Kalle
Kytölä and Moritz Doll) of the directory `Mathlib/Topology/Algebra/Module/Spaces`;
and to the files `Separation.lean`, `Bipolar.lean` and `Mazur.lean` of
the directory `TauCeti/Analysis/LocallyConvex` of Tau Ceti. Mathlib writes $E^*$ as
`StrongDual`, a pairing as a bilinear map $E\to F\to\mathbb{F}$, and the weak
topologies as the types `WeakBilin`, `WeakSpace` and `WeakDual`. Its
separation theorems are stated for convex sets in the real sense, with real parts of
functionals, and their complex forms ask $E$ to be locally convex as a real space, which is the
same condition. Mathlib proves the Banach–Alaoglu theorem only for normed spaces.
