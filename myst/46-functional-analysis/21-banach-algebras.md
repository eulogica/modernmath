(sec-banach-algebras)=
# Banach algebras and the spectrum

The spectrum of an element of a Banach algebra plays the role of the set of
eigenvalues of a matrix. It is never empty, its size is given by the spectral
radius formula, and in a commutative Banach algebra it is read off from the
characters through the Gelfand transform. These facts are the analytic
starting point of the theory of C*-algebras.

:::{prf:definition} Banach algebra
:label: def-banach-algebra

A *Banach algebra* is a complex algebra $A$ with a complete norm such
that $\|ab\|\leq\|a\|\,\|b\|$ for all $a,b\in A$. A *Banach $*$-algebra*
is a Banach algebra with a conjugate-linear involution $a\mapsto a^*$ such
that $(ab)^*=b^*a^*$ and $a^{**}=a$.
:::

:::{prf:definition} Spectrum
:label: def-spectrum

Let $A$ be a Banach algebra with unit $1$. The *spectrum* of $a\in A$ is
$$
\sigma(a)=\{\lambda\in\mathbb{C} : \lambda1-a\text{ is not invertible in }A\},
$$
its complement is the *resolvent set*, and
$\lambda\mapsto(\lambda1-a)^{-1}$ is the *resolvent function*. The *spectral radius* of $a$ is
$r(a)=\sup\{|\lambda| : \lambda\in\sigma(a)\}$.
:::

:::{prf:theorem}
:label: thm-spectrum-compact

In a unital Banach algebra, the spectrum of every element $a$ is a non-empty
compact subset of $\{\lambda\in\mathbb{C} : |\lambda|\leq\|a\|\}$, and the
resolvent function is analytic on $\mathbb{C}\setminus\sigma(a)$. If
$\|a\|<1$, then $1-a$ is invertible, with inverse $\sum_{n\geq0}a^n$.
:::

:::{prf:proof}
If $|\lambda|>\|a\|$, the series $\sum_{n\geq0}\lambda^{-n-1}a^n$ converges
in norm to $(\lambda1-a)^{-1}$. If $\lambda_01-a$ is invertible and
$|\lambda-\lambda_0|<\|(\lambda_01-a)^{-1}\|^{-1}$, then
$(\lambda1-a)^{-1}=\sum_{n\geq0}(\lambda_0-\lambda)^n(\lambda_01-a)^{-n-1}$.
So the resolvent set is open and contains $\{|\lambda|>\|a\|\}$, and the
resolvent function is analytic there and tends to $0$ at infinity. If
$\sigma(a)$ were empty, then for every continuous linear functional $f$ on
$A$ the function $\lambda\mapsto f((\lambda1-a)^{-1})$ would be a bounded
entire function vanishing at infinity, hence zero by Liouville's theorem, and
the Hahn–Banach theorem would give $(\lambda1-a)^{-1}=0$, which is absurd.
:::

:::{prf:lemma} Spectral mapping for polynomials
:label: lem-polynomial-spectral-mapping

If $p$ is a polynomial and $a$ is an element of a unital Banach algebra, then
$\sigma(p(a))=p(\sigma(a))$.
:::

:::{prf:proof}
Given $\alpha\in\mathbb{C}$, factor $p(z)-\alpha=c\prod_{i=1}^n(z-\beta_i)$.
Then $p(a)-\alpha1=c\prod_{i=1}^n(a-\beta_i1)$, and since the factors
commute, $p(a)-\alpha1$ is invertible if and only if every $a-\beta_i1$ is.
So $\alpha\in\sigma(p(a))$ if and only if $p(\beta)=\alpha$ for some
$\beta\in\sigma(a)$.
:::

:::{prf:proposition} Spectral radius formula
:label: prop-spectral-radius

For every element $a$ of a unital Banach algebra,
$r(a)=\lim_{n\to\infty}\|a^n\|^{1/n}$.
:::

:::{prf:proof}
The resolvent function is analytic on $\{|\lambda|>r(a)\}$, where it has the
Laurent series $\sum_{n\geq0}\lambda^{-n-1}a^n$. This series converges
absolutely for $|\lambda|>r(a)$, which gives
$\limsup_n\|a^n\|^{1/n}\leq r(a)$. Conversely, choose $\alpha\in\sigma(a)$
with $|\alpha|=r(a)$. By {prf:ref}`lem-polynomial-spectral-mapping`,
$\alpha^n\in\sigma(a^n)$, so $r(a)^n\leq\|a^n\|$ by
{prf:ref}`thm-spectrum-compact`. Hence
$\limsup_n\|a^n\|^{1/n}\leq r(a)\leq\inf_n\|a^n\|^{1/n}$, and the limit
exists.
:::

:::{prf:theorem}
:label: thm-simple-abelian

The only simple abelian unital Banach algebra is $\mathbb{C}$.
Compare {prf:ref}`rem-frobenius-analogues`.
:::

:::{prf:definition} Maximal ideal space and Gelfand transform
:label: def-gelfand-transform

A *multiplicative linear functional*, or *character*, of a
commutative Banach algebra $A$ is a non-zero homomorphism $\varphi\colon
A\to\mathbb{C}$. The set $\mathcal{M}_A$ of characters, with the weak*
topology, is the *maximal ideal space* of $A$. The *Gelfand
transform* of $a\in A$ is the function $\hat a$ on $\mathcal{M}_A$ given by
$\hat a(\varphi)=\varphi(a)$.
:::

:::{prf:theorem}
:label: thm-characters

The characters of a unital abelian Banach algebra are continuous, of norm
$1$, and $\varphi\mapsto\ker\varphi$ is a bijection from the characters onto
the maximal ideals.
:::

:::{prf:corollary}
:label: cor-maximal-ideal-space

The maximal ideal space of a unital abelian Banach algebra is a compact
Hausdorff space. The maximal ideal space of an abelian Banach algebra without
unit is locally compact.
:::

:::{prf:theorem}
:label: thm-gelfand-transform

The Gelfand transform $a\mapsto\hat a$ is a contractive algebra homomorphism
of an abelian Banach algebra $A$ into $C_0(\mathcal{M}_A)$, whose image
separates the points of $\mathcal{M}_A$.
If $A$ is unital, then $a$ is invertible if and only if $\hat a$ vanishes
nowhere on $\mathcal{M}_A$; consequently
$\sigma(a)=\{\varphi(a) : \varphi\in\mathcal{M}_A\}$ and
$\|\hat a\|_\infty=r(a)$.
:::

% history

The word spectrum comes from Hilbert's theory of quadratic forms in infinitely many variables
{cite:p}`Hilbert1906`. Hilbert's parameter is essentially the reciprocal of the one used here;
the present definition, for operators, is due to F. Riesz (I.2.6.2 of {cite}`Blackadar2006`),
whose book of 1913 gave the first separate account of the theory {cite:p}`Riesz1913`. That the
spectrum of a bounded operator on a complex Banach space is not empty, and that the resolvent is
analytic off the spectrum, was proved by Taylor in 1938 {cite:p}`TaylorAE1938`.

Complete normed algebras were studied by Nagumo in 1936, under the name of linear metric rings
{cite:p}`Nagumo1936`. In 1938 Mazur announced that a normed division algebra over the real
numbers is isomorphic to the real numbers, the complex numbers, or the quaternions
{cite:p}`Mazur1938`. The systematic theory of the commutative case is the work of Gelfand,
announced in 1939 {cite:p}`Gelfand1939` and published in full in 1941 {cite:p}`Gelfand1941`.
That paper contains most of what is proved here: the theorem that a complex Banach algebra that
is a field consists of the scalars only, with a proof by Liouville's theorem and with credit to
Mazur for the first proof (Satz 3), the correspondence between maximal ideals and homomorphisms
to the complex numbers (Satz 7), the spectral radius formula (Satz 8$'$), the compact space of
maximal ideals (Satz 9), and the homomorphism of the algebra into the continuous functions on it
(Satz 10). Gelfand spoke of normed rings; the name Banach algebra stands in the title of a paper
of Ambrose of 1945 {cite:p}`Ambrose1945`.

The text follows the first two sections of the first chapter of Davidson's book
{cite:p}`Davidson1996`.

% formalisation-note

The formalisation links on this page point to Mathlib, to the files
`Mathlib/Analysis/Normed/Ring/Basic.lean` (by Patrick Massot and Johannes Hölzl);
`Mathlib/Analysis/Normed/Module/Basic.lean` (by Patrick Massot and Johannes Hölzl);
`Mathlib/Topology/UniformSpace/Cauchy.lean` (by Johannes Hölzl and Mario Carneiro);
`Mathlib/Algebra/Star/Basic.lean` (by Kim Morrison);
`Mathlib/Algebra/Algebra/Spectrum/Basic.lean` (by Jireh Loreaux); `Spectrum.lean` and
`GelfandFormula.lean` (by Jireh Loreaux) and `Basic.lean` (by Frédéric Dupuis) of the
directory `Mathlib/Analysis/Normed/Algebra`; `Mathlib/Analysis/SpecificLimits/Normed.lean`
(by Anatole Dedecker, Sébastien Gouëzel, Yury Kudryashov, Dylan MacKenzie, and Patrick
Massot); `CharacterSpace.lean` (by Frédéric Dupuis) and `WeakDual.lean` (by Kalle Kytölä and
Moritz Doll) of the directory `Mathlib/Topology/Algebra/Module/Spaces`; and
`Mathlib/Analysis/CStarAlgebra/GelfandDuality.lean` (by Jireh Loreaux). The other links
point to Tau Ceti, to the file `TauCeti/Analysis/Normed/Algebra/Character/Basic.lean`. The
characters form the space `WeakDual.characterSpace` of the nonzero continuous multiplicative
functionals, with the weak\* topology, and the Gelfand transform is defined there for
algebras with unit.
