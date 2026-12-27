(sec-ideals-characters-banach-algebras)=
# Ideals and characters of Banach algebras

In a Banach algebra some algebraic conditions have topological consequences. A maximal ideal of a Banach algebra with unit is closed, and
a homomorphism to the scalars is continuous, of norm at most $1$. So the homomorphisms to the scalars form a compact set for the topology
of pointwise convergence. The theory is most useful for commutative complex Banach algebras, where the characters determine the spectra
({prf:ref}`thm-gelfand-transform`). This page treats what holds without these restrictions: the algebra need not be commutative, it
need not have a unit, and the scalars may be real.

This page contains the following statements.

* {prf:ref}`prop-closed-maximal-ideals`: closures of proper ideals, and maximal ideals.
* {prf:ref}`prop-quotient-banach-algebra`: quotients by closed ideals.
* {prf:ref}`def-character-space`: characters and the character space.
* {prf:ref}`prop-characters-contractive`: characters have norm at most $1$.
* {prf:ref}`ex-dense-maximal-ideal`: a dense maximal ideal in an incomplete algebra.
* {prf:ref}`thm-character-space-compact`: compactness of the character space.
* {prf:ref}`prop-characters-unitisation`: characters of the unitisation.
* {prf:ref}`prop-character-kernels`: characters and ideals of codimension one.
* {prf:ref}`ex-no-characters`: Banach algebras without characters.
* {prf:ref}`thm-automatic-continuity-characters`: homomorphisms into algebras with enough characters are continuous.

Throughout, $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and Banach algebras over $\mathbb{F}$ are those of
{prf:ref}`def-normed-algebra`. Ideals are linear subspaces. An ideal is proper if it is not the whole algebra, and a maximal left,
right, or two-sided ideal is one that is maximal among the proper ideals of the same kind.

:::{prf:proposition} Closed ideals
:label: prop-closed-maximal-ideals

Let $A$ be a Banach algebra over $\mathbb{F}$ with a unit $1\neq0$.

1. If a left or right ideal of $A$ contains an element $x$ with $\|1-x\|<1$, it is equal to $A$.
1. The closure of a proper left ideal is a proper left ideal, and the same holds for right ideals and for two-sided ideals.
1. The maximal left ideals, the maximal right ideals, and the maximal two-sided ideals of $A$ are closed.
:::

:::{prf:proof}
If $\|1-x\|<1$, then $x=1-(1-x)$ is invertible, with inverse $1+\sum_{n\geq1}(1-x)^n$. An ideal that contains an invertible element
contains $1$, so (1) holds. The closure of an ideal is an ideal of the same kind, because addition and multiplication are continuous. By
(1), a proper ideal does not meet the open ball of radius $1$ around $1$, so its closure does not contain $1$. This proves (2). If $I$ is
maximal, then its closure is a proper ideal that contains $I$, so it is equal to $I$.
:::

:::{prf:proposition} Quotients
:label: prop-quotient-banach-algebra

Let $A$ be a Banach algebra over $\mathbb{F}$, and let $I$ be a closed two-sided ideal of $A$. Then $A/I$, with the quotient norm
$\|a+I\|=\inf\{\|a+x\|:x\in I\}$, is a Banach algebra over $\mathbb{F}$. If $A$ has a unit of norm $1$ and $I\neq A$, then the unit of
$A/I$ has norm $1$.
:::

:::{prf:proof}
By {prf:ref}`prop-quotient-space`, $A/I$ is a Banach space. For $a,b\in A$ and $x,y\in I$ we have $(a+x)(b+y)\in ab+I$, so
$\|ab+I\|\leq\|a+x\|\,\|b+y\|$. Taking the infimum over $x$ and $y$ gives $\|ab+I\|\leq\|a+I\|\,\|b+I\|$. If $\|1\|=1$ and $I\neq A$, then
$\|1+I\|\leq1$, and $\|1+I\|\geq1$ by {prf:ref}`def-normed-algebra`, since $1+I\neq0$.
:::

:::{prf:definition} Characters and the character space
:label: def-character-space

Let $A$ be a Banach algebra over $\mathbb{F}$. A *character* of $A$ is a non-zero homomorphism $\varphi\colon A\to\mathbb{F}$, that
is, a linear map with $\varphi(ab)=\varphi(a)\varphi(b)$ for all $a,b\in A$ that is not identically $0$. The *character space*
$\Phi_A$ is the set of the characters of $A$ with the topology of pointwise convergence on $A$, the coarsest topology for which the
functions $\varphi\mapsto\varphi(a)$, $a\in A$, are continuous.
:::

If $A$ has a unit, then $\varphi(1)=1$ for every character $\varphi$, because $\varphi(a)=\varphi(1)\varphi(a)$ for all $a$. For a
commutative Banach algebra over $\mathbb{C}$, the space $\Phi_A$ is the maximal ideal space of {prf:ref}`def-gelfand-transform`.

:::{prf:proposition} Characters are contractive
:label: prop-characters-contractive

Let $A$ be a Banach algebra over $\mathbb{F}$, and let $\varphi\colon A\to\mathbb{F}$ be a homomorphism. Then $\varphi(a)\in\sigma'(a)$
and $|\varphi(a)|\leq\|a\|$ for every $a\in A$. In particular $\varphi$ is continuous, and $\|\varphi\|\leq1$. If $A$ has a unit of norm
$1$ and $\varphi\neq0$, then $\|\varphi\|=1$.
:::

:::{prf:proof}
We have $\varphi(a)\in\sigma'(a)$ by {prf:ref}`prop-quasi-spectrum-rules`(1), and $|\varphi(a)|\leq\|a\|$ by
{prf:ref}`thm-quasi-spectrum-compact`(1). If $\|1\|=1$ and $\varphi\neq0$, then $\varphi(1)=1$ gives $\|\varphi\|\geq1$.
:::

:::{prf:example} A dense maximal ideal
:label: ex-dense-maximal-ideal

{prf:ref}`prop-closed-maximal-ideals` and {prf:ref}`prop-characters-contractive` fail for normed algebras that are not complete. Let
$A=\mathbb{F}[t]$ with the norm $\|p\|=\sup\{|p(s)|:0\leq s\leq1\}$. This is a normed algebra with a unit of norm $1$. The homomorphism
$\varphi(p)=p(2)$ is not continuous, because $\|t^n\|=1$ and $\varphi(t^n)=2^n$. Its kernel $I$ is an ideal of codimension one, so it is
maximal. The closure of $I$ is a subspace that contains $I$. If it were $I$, then $\varphi$ would be continuous, since a linear functional
with closed kernel is continuous. So $I$ is dense in $A$.
:::

:::{prf:theorem} The character space
:label: thm-character-space-compact

Let $A$ be a Banach algebra over $\mathbb{F}$.

1. The set $\Phi_A\cup\{0\}$ of all homomorphisms $A\to\mathbb{F}$ is a weak* closed subset of the closed unit ball of $A^*$. So it is
   a compact Hausdorff space for the topology of pointwise convergence.
1. The character space $\Phi_A$ is a locally compact Hausdorff space. For every $a\in A$ the function
   $\hat a\colon\Phi_A\to\mathbb{F}$, $\hat a(\varphi)=\varphi(a)$, is continuous and vanishes at infinity, and
   $\|\hat a\|_\infty\leq\|a\|$.
1. If $A$ has a unit, then $\Phi_A$ is compact.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-characters-contractive`, every homomorphism $A\to\mathbb{F}$ belongs to the closed unit ball $B$ of $A^*$,
and the topology of pointwise convergence is the weak* topology on it. The set of the homomorphisms is the intersection of the sets
$\{f\in B:f(ab)=f(a)f(b)\}$ for $a,b\in A$. These sets are weak* closed, because $f\mapsto f(ab)$ and $f\mapsto f(a)f(b)$ are weak*
continuous. The ball $B$ is weak* compact by {prf:ref}`thm-banach-alaoglu`, and it is Hausdorff.

(2) The space $\Phi_A$ is an open subset of the compact Hausdorff space $\Phi_A\cup\{0\}$, so it is locally compact and Hausdorff. The
function $\hat a$ is continuous by the definition of the topology. For $\varepsilon>0$ the set
$\{\varphi\in\Phi_A\cup\{0\}:|\varphi(a)|\geq\varepsilon\}$ is closed in $\Phi_A\cup\{0\}$ and does not contain $0$. So it is a compact
subset of $\Phi_A$, and $\hat a$ vanishes at infinity. The estimate is {prf:ref}`prop-characters-contractive`.

(3) If $A$ has a unit $1$, then $\Phi_A=\{\varphi\in\Phi_A\cup\{0\}:\varphi(1)=1\}$ is closed in $\Phi_A\cup\{0\}$.
:::

By the theorem, $a\mapsto\hat a$ is a contractive homomorphism of $A$ into $C_0(\Phi_A,\mathbb{F})$. It is the Gelfand transform if $A$ is
commutative and $\mathbb{F}=\mathbb{C}$.

:::{prf:proposition} Characters of the unitisation
:label: prop-characters-unitisation

Let $A$ be a Banach algebra over $\mathbb{F}$, and let $A^+$ be its unitisation. The restriction $\psi\mapsto\psi|_A$ is a homeomorphism
of $\Phi_{A^+}$ onto $\Phi_A\cup\{0\}$. Its inverse maps $\varphi$ to $\varphi^+$, where $\varphi^+(\lambda+a)=\lambda+\varphi(a)$.
:::

:::{prf:proof}
The characters of $A^+$ are the unital homomorphisms $A^+\to\mathbb{F}$. By {prf:ref}`prop-unitisation-universal`, restriction to
$A$ is a bijection of the set of these onto the set of all homomorphisms $A\to\mathbb{F}$, with the inverse $\varphi\mapsto\varphi^+$.
Restriction is continuous for the topologies of pointwise convergence, and so is its inverse, since
$\varphi^+(\lambda+a)=\lambda+\varphi(a)$ depends continuously on $\varphi$ for every $\lambda+a$.
:::

:::{prf:proposition} Kernels of characters
:label: prop-character-kernels

Let $A$ be a Banach algebra over $\mathbb{F}$ with a unit $1\neq0$. The map $\varphi\mapsto\ker\varphi$ is a bijection of $\Phi_A$ onto
the set of the two-sided ideals of $A$ of codimension one. These ideals are closed, and they are maximal as left ideals, as right ideals,
and as two-sided ideals.
:::

:::{prf:proof}
The kernel of a character is a two-sided ideal of codimension one, and it is closed by {prf:ref}`prop-characters-contractive`. A
subspace of codimension one is contained in no larger proper subspace, so the ideal is maximal in each of the three senses. A character
$\varphi$ is determined by its kernel, because $a-\varphi(a)1\in\ker\varphi$ and $1\notin\ker\varphi$: the number $\varphi(a)$ is the only
$\lambda\in\mathbb{F}$ with $a-\lambda1\in\ker\varphi$. Conversely, let $I$ be a two-sided ideal of codimension one. Then $1\notin I$, so
every element of $A/I$ is a multiple of the unit $1+I$, and $\lambda\mapsto\lambda1+I$ is an isomorphism of $\mathbb{F}$ onto the algebra
$A/I$. The quotient map followed by the inverse of this isomorphism is a character with the kernel $I$.
:::

If $A$ is commutative and $\mathbb{F}=\mathbb{C}$, all maximal ideals have codimension one ({prf:ref}`thm-characters`). The following
example shows that both conditions are needed.

:::{prf:example} Banach algebras without characters
:label: ex-no-characters

1. For $n\geq2$, the algebra $M_n(\mathbb{F})$ of the $n\times n$ matrices, with the operator norm, has no characters. Let $e_{ij}$ be
   the matrix with the entry $1$ at the place $(i,j)$ and $0$ elsewhere, and let $\varphi\colon M_n(\mathbb{F})\to\mathbb{F}$ be a
   homomorphism. If $i\neq j$, then $e_{ij}^2=0$ gives $\varphi(e_{ij})=0$, and then $\varphi(e_{ii})=\varphi(e_{ij})\varphi(e_{ji})=0$. So
   $\varphi=0$.
1. The field $\mathbb{C}$, regarded as a Banach algebra over $\mathbb{R}$, is commutative and has no characters: a unital homomorphism
   $\mathbb{C}\to\mathbb{R}$ would map $i$ to a real number with square $-1$. Its zero ideal is maximal and has codimension two.
1. If $E$ is a Banach space with the product $xy=0$, then $\varphi(x)^2=\varphi(x^2)=0$ for every homomorphism
   $\varphi\colon E\to\mathbb{F}$. So $\Phi_E$ is empty.
:::

:::{prf:theorem} Automatic continuity
:label: thm-automatic-continuity-characters

Let $A$ and $B$ be Banach algebras over $\mathbb{F}$, and suppose that for every $b\in B$ with $b\neq0$ there is a character $\varphi$ of
$B$ with $\varphi(b)\neq0$. Then every homomorphism $\theta\colon A\to B$ is continuous. In particular, any two complete algebra norms on
$B$ are equivalent.
:::

:::{prf:proof}
By the closed graph theorem ({prf:ref}`thm-closed-graph`) it is enough to show that the graph of $\theta$ is closed. Since $\theta$ is
linear, we have to show: if $a_n\to0$ in $A$ and $\theta(a_n)\to b$ in $B$, then $b=0$. Let $\varphi$ be a character of $B$. Then
$\varphi$ and $\varphi\circ\theta$ are homomorphisms to $\mathbb{F}$, so they are continuous by
{prf:ref}`prop-characters-contractive`. Hence $\varphi(b)=\lim_n\varphi(\theta(a_n))=0$. This holds for every character of $B$, so
$b=0$ by hypothesis.

If $B$ is a Banach algebra for each of two norms, the identity map is continuous in both directions by the first part. The hypothesis on
$B$ does not depend on the norm.
:::

% history

The results of this page go back to Gelfand's paper on normed rings of 1941, where they are proved for commutative complex Banach algebras
with a unit {cite:p}`Gelfand1941`. It shows that the closure of a proper ideal is proper (Satz 2), that the quotient by a closed ideal is
again a complete normed ring (Hilfssatz 4), that maximal ideals are closed (Satz 4), and that the maximal ideals are the kernels of the
homomorphisms to the complex numbers (Satz 7). It topologises the set of maximal ideals so that it becomes a compact Hausdorff space
(Satz 9), and it shows that a ring in which only $0$ lies in all maximal ideals has only one complete norm, up to equivalence (Satz 17).
According to Dales, the first explicit statement of the theorem on homomorphisms, {prf:ref}`thm-automatic-continuity-characters`, is in
a paper of Shilov of 1947 (Notes 2.3.41 of {cite}`Dales2000`).

In 1949 Kaplansky noted the statement on quotients for normed algebras with real or complex scalars, complete or not
(Section 2 of {cite}`Kaplansky1949Normed`).

% formalisation-note

The results on closed ideals are formalised in Mathlib for left ideals, in the file `Mathlib/Analysis/Normed/Ring/Units.lean` by
Heather Macbeth. The character space is defined in `Mathlib/Topology/Algebra/Module/Spaces/CharacterSpace.lean` by Frédéric Dupuis,
for arbitrary topological algebras. The estimate for characters is in `Mathlib/Analysis/Normed/Algebra/Spectrum.lean` by Jireh
Loreaux, and the compactness of the character space of an algebra with unit in `Mathlib/Analysis/Normed/Algebra/Basic.lean` by
Frédéric Dupuis. The statements on two-sided ideals, quotients, the character space of an
algebra without a unit, the characters of the unitisation, and automatic continuity are
linked to Tau Ceti, to the files `TauCeti/Topology/Algebra/Ring/TwoSidedIdeal/Basic.lean`;
`TauCeti/Analysis/Normed/Ring/TwoSidedIdeal.lean`; `Basic.lean` and `Unitization.lean` of
the directory `TauCeti/Analysis/Normed/Algebra/Character`;
`TauCeti/Analysis/Normed/Algebra/AutomaticContinuity/Commutative.lean`; and
`TauCeti/Analysis/Normed/Algebra/SeparatingIdeal/NormUniqueness.lean`.
