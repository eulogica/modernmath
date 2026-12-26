(sec-modular-function-and-lattices)=
# The modular function, and quotients by discrete subgroups

A left Haar measure on a locally compact group $G$ need not be invariant under translations from the right. A translation from the right
multiplies it by a number, and these numbers form the modular function of $G$. If the modular function is $1$ on a discrete subgroup
$\Gamma$, then the Haar measure of $G$ gives an invariant measure on the space $G/\Gamma$ of the cosets. If this measure is finite, then
$\Gamma$ is a lattice in $G$. For example, $\mathbb{Z}^n$ is a lattice in $\mathbb{R}^n$.

This page contains, as its main results, the properties of the modular function ({prf:ref}`thm-modular-function`), the construction and
the uniqueness of the invariant measure on the quotient by a discrete subgroup
({prf:ref}`thm-invariant-measure-on-quotient-by-discrete-subgroup`), and the theorem that a group with a lattice is unimodular
({prf:ref}`thm-lattice-implies-unimodular`).

It also contains classes of unimodular groups ({prf:ref}`prop-unimodular-groups`); a group that is not unimodular
({prf:ref}`ex-modular-function-of-affine-group`); fundamental domains of discrete subgroups
({prf:ref}`prop-fundamental-domains-of-discrete-subgroups`); the formula for the integral of a product with a function on the
quotient ({prf:ref}`cor-unfolding`); quotient groups ({prf:ref}`prop-haar-measure-of-quotient-by-discrete-subgroup`); and
examples of lattices ({prf:ref}`ex-lattices-in-locally-compact-groups`).

**Conventions.** On this page $G$ is a locally compact group, which is assumed to be a Hausdorff space, and $e$ is its neutral
element. The letter $\mu$ denotes a left Haar measure on $G$, and $C_c(G)$ is the space of the continuous functions
$f\colon G\to\mathbb{R}$ with compact support. For a subgroup $\Gamma$ of $G$ the map $\pi\colon G\to G/\Gamma$, $x\mapsto x\Gamma$, is
the projection to the space of the cosets with the quotient topology, and $G$ acts on $G/\Gamma$ by $(g,x\Gamma)\mapsto gx\Gamma$. The
letter $E$ denotes a Banach space over $\mathbb{R}$ or $\mathbb{C}$.

(sec-mfl-modular-function)=
## The modular function

:::{prf:theorem} Modular function of a locally compact group
:label: thm-modular-function

Let $G$ be a locally compact group.

1. There is exactly one function $\Delta\colon G\to(0,\infty)$ such that $\mu(Ax)=\Delta(x)\mu(A)$ for every left Haar measure $\mu$ on
   $G$, every Borel set $A\subseteq G$, and every $x\in G$. It is a continuous homomorphism to the multiplicative group $(0,\infty)$. It is
   the *modular function* of $G$.
1. Let $\mu$ be a left Haar measure on $G$, let $x\in G$, and let $f\colon G\to[0,\infty]$ be a Borel function or $f\colon G\to E$
   integrable. Then $\int f(yx)\,d\mu(y)=\Delta(x)^{-1}\int f\,d\mu$.
1. $\int f(x^{-1})\,d\mu(x)=\int f(x)\,\Delta(x)^{-1}\,d\mu(x)$ for every $f\in C_c(G)$ and every left Haar measure $\mu$ on $G$.
:::

:::{prf:proof}
(1) Let $x\in G$. The map $\alpha_x\colon G\to G$, $y\mapsto x^{-1}yx$, is an automorphism of $G$ and a homeomorphism, and
$\mu(\alpha_x(A))=\mu(x^{-1}Ax)=\mu(Ax)$. So the first claim is {prf:ref}`prop-modulus-of-automorphism`(1) with
$\Delta(x)=\delta(\alpha_x)$. From $\mu(Axy)=\Delta(y)\mu(Ax)$ we obtain $\Delta(xy)=\Delta(x)\Delta(y)$. The formula in (2) holds,
because the image of $\mu$ under $y\mapsto yx$ is the measure $A\mapsto\mu(Ax^{-1})=\Delta(x)^{-1}\mu(A)$. Let $f\in C_c(G)$ with $f\geq0$
and $f\neq0$, and let $\check\mu(A)=\mu(A^{-1})$. By (2)

$$
\Delta(x)^{-1}\int f\,d\mu=\int f(yx)\,d\mu(y)=\int f(y^{-1}x)\,d\check\mu(y) ,
$$

and the last integral is a continuous function of $x$ by {prf:ref}`lem-translated-integrals-continuous`(2). Since $\int f\,d\mu>0$, the
function $\Delta$ is continuous.

(3) The formula $J(f)=\int f(x)\Delta(x)^{-1}\,d\mu(x)$ defines a positive linear functional on $C_c(G)$. For $y\in G$ we have by (2)

$$
\begin{gathered}
\int f(xy)\,\Delta(x)^{-1}\,d\mu(x)=\Delta(y)\int f(xy)\,\Delta(xy)^{-1}\,d\mu(x)\\
{}=\int f(x)\,\Delta(x)^{-1}\,d\mu(x) .
\end{gathered}
$$

By {prf:ref}`thm-riesz-markov-kakutani` there is a regular Borel measure $\varrho$ with $J(f)=\int f\,d\varrho$, and $\varrho$ is right
invariant, because regular measures with the same integrals are equal. The measure $\check\mu$ is also a right Haar measure. So there is a
number $c>0$ with $\int f(x)\Delta(x)^{-1}\,d\mu(x)=c\int f(x^{-1})\,d\mu(x)$ for every $f\in C_c(G)$. Let $\varepsilon>0$. There is an
open neighbourhood $U=U^{-1}$ of $e$ with $|\Delta(x)^{-1}-1|<\varepsilon$ for $x\in U$. Let $f\in C_c(G)$ be a function that vanishes
outside $U$ with $f\geq0$, $f\neq0$, and $f(x^{-1})=f(x)$ for every $x$. Then $|c-1|\int f\,d\mu\leq\varepsilon\int f\,d\mu$. So $c=1$.
:::

:::{prf:definition} Unimodular groups
:label: def-unimodular-group

A locally compact group $G$ is *unimodular* if its modular function is $1$ at every point. This means that every left Haar measure on
$G$ is also a right Haar measure.
:::

:::{prf:proposition} Classes of unimodular groups
:label: prop-unimodular-groups

Let $G$ be a locally compact group with the modular function $\Delta$.

1. If $K$ is a compact subgroup of $G$, then $\Delta(x)=1$ for every $x\in K$.
1. If $G$ is compact, abelian, or discrete, then $G$ is unimodular.
1. Let $N$ be the closure of the commutator subgroup $[G,G]$. Then $\Delta(x)=1$ for every $x\in N$. If $G/N$ is compact, then $G$ is
   unimodular.
1. If there is a Borel set $A\subseteq G$ with $0<\mu(A)<\infty$ and $x^{-1}Ax=A$ for every $x\in G$, then $G$ is unimodular.
:::

:::{prf:proof}
(1) The set $\Delta(K)$ is a compact subgroup of $(0,\infty)$. If it contained a number $t\neq1$, it would contain the unbounded set of
the numbers $t^n$ with $n\in\mathbb{Z}$.

(4) We have $\mu(A)=\mu(x^{-1}Ax)=\mu(Ax)=\Delta(x)\mu(A)$.

(2) For compact groups this is (1), and for abelian groups it is clear. If $G$ is discrete, we use (4) for $A=\{e\}$.

(3) Since $(0,\infty)$ is abelian, $\Delta$ is $1$ on every commutator, and by continuity it is $1$ on $N$. So $\Delta$ defines a
continuous homomorphism on $G/N$. If $G/N$ is compact, then $\Delta(G)$ is a compact subgroup of $(0,\infty)$, and hence it is $\{1\}$ as
in (1).
:::

:::{prf:example} The affine group of the line
:label: ex-modular-function-of-affine-group

Let $G=(0,\infty)\times\mathbb{R}$ with the multiplication $(a,b)(a',b')=(aa',ab'+b)$, as in {prf:ref}`ex-haar-measures`(3). The
modular function of $G$ is $\Delta(a,b)=\frac1a$. So $G$ is not unimodular.
:::

:::{prf:proof}
The left Haar measure $\mu$ has the density $a^{-2}$ with respect to the area. The translation $(a,b)\mapsto(aa',ab'+b)$ multiplies areas
by $a'$, and it multiplies the density by $(a')^{-2}$. So $\mu(A(a',b'))=\frac1{a'}\mu(A)$.
:::

(sec-mfl-quotients)=
## Quotients by discrete subgroups

:::{prf:proposition} Fundamental domains of discrete subgroups
:label: prop-fundamental-domains-of-discrete-subgroups

Let $G$ be a locally compact group with a countable base, and let $\Gamma$ be a discrete subgroup of $G$. The group $\Gamma$ acts on $G$
by $(\gamma,x)\mapsto x\gamma^{-1}$.

1. The group $\Gamma$ is countable, and this action has a strict fundamental domain $F$ that is a Borel set. So for every $x\in G$
   there is exactly one $\gamma\in\Gamma$ with $x\gamma\in F$. If $F$ has this property and $g\in G$, then $gF$ has it too.
1. Every right Haar measure $\varrho$ on $G$ is invariant under this action. If $K\subseteq G$ is a compact set with $K\Gamma=G$, then
   $\varrho(F)\leq\varrho(K)<\infty$.
1. A left Haar measure $\mu$ on $G$ is invariant under this action if and only if $\Delta(\gamma)=1$ for every $\gamma\in\Gamma$.
:::

:::{prf:proof}
(1) Since $\Gamma$ is discrete, there is an open neighbourhood $V$ of $e$ with $V^{-1}V\cap\Gamma=\{e\}$. For $x\in G$ and $\gamma\neq e$
the sets $xV$ and $xV\gamma^{-1}$ are disjoint. So every point has an open neighbourhood that is disjoint from its other translates. A
discrete subset of a space with a countable base is countable. Now
{prf:ref}`thm-fundamental-domains-of-properly-discontinuous-actions`(1) gives $F$. The last claim holds, because left translations
commute with the action.

(2) The first claim is clear. The second one is {prf:ref}`prop-packing-and-covering`(2), since $F$ is a fundamental domain for
$\varrho$.

(3) This follows from $\mu(A\gamma)=\Delta(\gamma)\mu(A)$.
:::

:::{prf:theorem} Invariant measure on the quotient by a discrete subgroup
:label: thm-invariant-measure-on-quotient-by-discrete-subgroup

Let $G$ be a locally compact group with a countable base, let $\mu$ be a left Haar measure on $G$, and let $\Gamma$ be a discrete subgroup
of $G$.

1. Let $\Delta(\gamma)=1$ for every $\gamma\in\Gamma$, and let $F$ be a Borel set that is a strict fundamental domain as in
   {prf:ref}`prop-fundamental-domains-of-discrete-subgroups`(1). The formula $\bar\mu(C)=\mu(\pi^{-1}(C)\cap F)$ defines a Borel
   measure on $G/\Gamma$ that is invariant under $G$, finite on the compact sets, and not zero. It does not depend on $F$.
1. In the situation of (1) let $f\colon G\to[0,\infty]$ be a Borel function or $f\colon G\to E$ integrable. Then

   $$
   \int_Gf\,d\mu=\int_{G/\Gamma}\sum_{\gamma\in\Gamma}f(x\gamma)\,d\bar\mu(x\Gamma) .
   $$

1. If there is a $\sigma$-finite Borel measure $\nu\neq0$ on $G/\Gamma$ that is invariant under $G$, then $\Delta(\gamma)=1$ for every
   $\gamma\in\Gamma$, and $\nu=c\bar\mu$ with a number $c\in(0,\infty)$.
:::

:::{prf:proof}
The orbits of $\Gamma$ in $G$ are the cosets $x\Gamma$. A set $C\subseteq G/\Gamma$ is a Borel set if and only if $\pi^{-1}(C)$ is a Borel
set: the map $\pi$ is continuous and open, and with the neighbourhoods $xV$ in the proof of
{prf:ref}`prop-fundamental-domains-of-discrete-subgroups`(1) the space $G/\Gamma$ is covered by countably many open sets $\pi(xV)$
such that $\pi\colon xV\to\pi(xV)$ is a homeomorphism.

(1) and (2) By {prf:ref}`thm-measure-on-orbit-space` the formula defines a measure that does not depend on $F$, and (2) holds. For
$f=1_G$ we see that $\bar\mu\neq0$. Let $g\in G$. Then $gF$ is also a strict fundamental domain, and so

$$
\bar\mu(gC)=\mu(g\pi^{-1}(C)\cap gF)=\mu(\pi^{-1}(C)\cap F)=\bar\mu(C) .
$$

Let $W$ be a compact neighbourhood of $e$. A compact subset of $G/\Gamma$ is covered by finitely many sets $\pi(xW)$, and
$\bar\mu(\pi(xW))\leq\mu(xW)<\infty$ by (2) for $f=1_{xW}$.

(3) For a Borel set $A\subseteq G$ let $\nu'(A)=\int\sum_\gamma1_A(x\gamma)\,d\nu(x\Gamma)$. This is a Borel measure on $G$ by the
monotone convergence theorem. It is left invariant, since $\nu$ is invariant under $G$, and $\nu'(A\gamma)=\nu'(A)$ for every
$\gamma\in\Gamma$. There are Borel sets $C_1,C_2,\dots$ with union $G/\Gamma$ and $\nu(C_k)<\infty$. Let $F$ be a strict fundamental
domain that is a Borel set. The countably many sets $\pi^{-1}(C_k)\cap F\gamma$ cover $G$, and $\nu'(\pi^{-1}(C_k)\cap F\gamma)=\nu(C_k)$.
So $\nu'$ is $\sigma$-finite and not zero. The group $G$ with its Borel sets is a measurable group, and so there is a number
$c\in(0,\infty)$ with $\nu'=c\mu$ by {prf:ref}`thm-uniqueness-on-measurable-groups`. Hence $\mu(A\gamma)=\mu(A)$ for all $A$ and
$\gamma$, that is, $\Delta(\gamma)=1$. For a Borel set $C\subseteq G/\Gamma$ we obtain $\nu(C)=\nu'(\pi^{-1}(C)\cap F)=c\,\bar\mu(C)$.
:::

:::{prf:corollary} Unfolding an integral
:label: cor-unfolding

In the situation of {prf:ref}`thm-invariant-measure-on-quotient-by-discrete-subgroup`(1) let $f\colon G\to\mathbb{C}$ be integrable for
$\mu$, and let $h\colon G/\Gamma\to\mathbb{C}$ be a bounded Borel function. Then

$$
\int_Gf(x)\,h(x\Gamma)\,d\mu(x)=\int_{G/\Gamma}\Big(\sum_{\gamma\in\Gamma}f(x\gamma)\Big)h(x\Gamma)\,d\bar\mu(x\Gamma) .
$$
:::

:::{prf:proof}
We apply {prf:ref}`thm-invariant-measure-on-quotient-by-discrete-subgroup`(2) to the integrable function $x\mapsto f(x)h(x\Gamma)$.
:::

:::{prf:proposition} Haar measure of a quotient group
:label: prop-haar-measure-of-quotient-by-discrete-subgroup

Let $G$ be a locally compact group with a countable base, let $\mu$ be a left Haar measure on $G$, and let $\Gamma$ be a discrete normal
subgroup of $G$. Then $\Delta(\gamma)=1$ for every $\gamma\in\Gamma$, and the measure $\bar\mu$ of
{prf:ref}`thm-invariant-measure-on-quotient-by-discrete-subgroup`(1) is a left Haar measure on the locally compact group $G/\Gamma$.
:::

:::{prf:proof}
The group $G/\Gamma$ is locally compact with a countable base. Let $\nu$ be a left Haar measure on it. This is a $\sigma$-finite measure
that is invariant under $G$. So {prf:ref}`thm-invariant-measure-on-quotient-by-discrete-subgroup`(3) gives both claims.
:::

(sec-mfl-lattices)=
## Lattices

:::{prf:definition} Lattices in locally compact groups
:label: def-lattice-in-locally-compact-group

Let $G$ be a locally compact group with a countable base. A *lattice* in $G$ is a discrete subgroup $\Gamma$ for which there is a
finite Borel measure on $G/\Gamma$ that is invariant under $G$ and not zero. A discrete subgroup $\Gamma$ is *cocompact* if
$G/\Gamma$ is compact.
:::

:::{prf:theorem} Lattices and unimodular groups
:label: thm-lattice-implies-unimodular

Let $G$ be a locally compact group with a countable base, let $\varrho$ be a right Haar measure on $G$, let $\Gamma$ be a discrete
subgroup of $G$, and let $F$ be a Borel set that is a strict fundamental domain as in
{prf:ref}`prop-fundamental-domains-of-discrete-subgroups`(1).

1. The number $\varrho(F)$ does not depend on the choice of $F$. The group $\Gamma$ is a lattice in $G$ if and only if
   $\varrho(F)<\infty$.
1. If $\Gamma$ is a lattice in $G$, then $G$ is unimodular.
1. If $\Gamma$ is cocompact, then $\Gamma$ is a lattice in $G$.
:::

:::{prf:proof}
The measure $\varrho$ is invariant under the action of $\Gamma$. So $\varrho(F)$ does not depend on $F$ by
{prf:ref}`thm-integrals-of-invariant-functions-over-fundamental-domains`(3).

Suppose that $\varrho(F)<\infty$, and let $g\in G$. The measure $A\mapsto\varrho(gA)$ is a right Haar measure, and so it is $t\varrho$ for
a number $t>0$. Since $gF$ is also a strict fundamental domain, $t\varrho(F)=\varrho(gF)=\varrho(F)$. Here $0<\varrho(F)<\infty$, because
$G$ is the union of the sets $F\gamma$. So $t=1$, and $\varrho$ is left invariant. Hence $G$ is unimodular. By
{prf:ref}`thm-invariant-measure-on-quotient-by-discrete-subgroup`(1) there is an invariant measure on $G/\Gamma$ with the total mass
$\varrho(F)$, and $\Gamma$ is a lattice.

Conversely let $\Gamma$ be a lattice, and let $\nu\neq0$ be a finite invariant Borel measure on $G/\Gamma$. By
{prf:ref}`thm-invariant-measure-on-quotient-by-discrete-subgroup`(3) we have $\Delta(\gamma)=1$ for $\gamma\in\Gamma$ and
$\nu=c\bar\mu$ with $c>0$. So there is a continuous function $D\colon G/\Gamma\to(0,\infty)$ with $D(x\Gamma)=\Delta(x)$. The image
measure $D_*\nu$ is a finite measure on $(0,\infty)$, not zero, and it is invariant under the multiplication by $\Delta(g)$ for every
$g\in G$, since $D(gx\Gamma)=\Delta(g)D(x\Gamma)$. If there were a number $t=\Delta(g)>1$, then the disjoint intervals $[t^n,t^{n+1})$
with $n\in\mathbb{Z}$, which cover $(0,\infty)$, would all have the same measure, and the measure would be zero or infinite. So
$\Delta=1$, and $G$ is unimodular. This proves (2). Now $\varrho$ is also a left Haar measure, and $\varrho(F)<\infty$, since
$\bar\mu(G/\Gamma)=\mu(F)$ is finite.

(3) Let $W$ be a compact neighbourhood of $e$. The compact space $G/\Gamma$ is covered by finitely many sets $\pi(xW)$. So there is a
compact set $K$ with $K\Gamma=G$, and $\varrho(F)<\infty$ by {prf:ref}`prop-fundamental-domains-of-discrete-subgroups`(2). The
claim follows from (1).
:::

:::{prf:example} Lattices
:label: ex-lattices-in-locally-compact-groups

1. The group $\mathbb{Z}^n$ is a cocompact lattice in $\mathbb{R}^n$.
1. Let $G=\mathbb{R}^3$ with the multiplication $(x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy')$. This is the Heisenberg group of the upper
   triangular matrices with three rows and with $1$ on the diagonal. The subgroup $\Gamma=\mathbb{Z}^3$ is a cocompact lattice in $G$, and
   $[0,1)^3$ is a strict fundamental domain. Lebesgue measure is a left and a right Haar measure on $G$.
1. A subgroup of a countable discrete group is a lattice if and only if its index is finite.
1. The group in {prf:ref}`ex-modular-function-of-affine-group` has no lattice.
:::

:::{prf:proof}
(1) The set $[0,1)^n$ is a strict fundamental domain by {prf:ref}`ex-fundamental-domains-of-translations`, and the image of $[0,1]^n$
is the whole quotient.

(2) The translations of $G$ are affine maps of $\mathbb{R}^3$ whose linear parts have the determinant $1$. So Lebesgue measure is
invariant from both sides. Let $(x,y,z)\in G$. For integers $p,q,r$ we have $(x,y,z)(p,q,r)=(x+p,y+q,z+r+xq)$. There are unique integers
$p$ and $q$ with $x+p,y+q\in[0,1)$, and then there is a unique integer $r$ with $z+xq+r\in[0,1)$. The image of the compact set $[0,1]^3$
is $G/\Gamma$.

(3) The counting measure is a right Haar measure, and a strict fundamental domain contains exactly one element of every coset.

(4) This group is not unimodular.
:::

% history
The modular function is treated in the book of Cohn as a consequence of the uniqueness of Haar measure (Section 9.3,
pp. 293–297 of {cite}`Cohn2013`). This page does not trace it to its first appearance.

Siegel's paper of 1943 treats a discrete subgroup $H$ of a locally compact group with a countable base and a Borel set $F$ that meets
every coset in exactly one point. The volume of a set of cosets is defined there by the part of $F$ that lies over it. If the volume of
$F$ is finite, then the given invariant volume on the group is invariant from both sides. The proof is the one in the text: a translate of
$F$ from the other side has the same property, and so it has the same volume (Lemma 5, p. 680 of {cite}`Siegel1943`). According to Siegel, the
group of the integral matrices with determinant $1$ or $-1$ has a fundamental set of finite volume in the group of the real matrices with
determinant $1$ or $-1$, and this follows from Minkowski's theory of the reduction of positive quadratic forms (p. 675 of {cite}`Siegel1943`).

Bekka, de la Harpe, and Valette treat the quotients $G/H$ by arbitrary closed subgroups $H$. There is an invariant measure on $G/H$ if and
only if the modular function of $H$ is the restriction of the modular function of $G$ (Corollary B.1.7,
p. 330 of {cite}`BekkaHarpeValette2008`). A lattice is defined there as in the text, without the assumption of a countable base
(Definition B.2.1, p. 332 of {cite}`BekkaHarpeValette2008`).

The text follows Siegel and the appendix of {cite:p}`BekkaHarpeValette2008`, and Mathlib in the use of fundamental domains.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files `Mathlib/MeasureTheory/Group/ModularCharacter.lean` (by Noam
Atar) and `Mathlib/MeasureTheory/Measure/Haar/Quotient.lean` (by Alex Kontorovich and Heather Macbeth), and to Tau Ceti, to the
directory `TauCeti/MeasureTheory/Group`: the files `ModularCharacter.lean`,
`ModularCharacter/FiniteCovolume.lean`, `ProperlyDiscontinuous.lean`, `FundamentalDomain/Compact.lean`, and
`Lattice.lean` (by the contributors of Tau Ceti). The modular character of Mathlib is the function $x\mapsto\Delta(x)^{-1}$ in
the notation of this page.
