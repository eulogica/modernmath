(sec-fourier-series-compact-abelian-groups)=
# Fourier series on compact abelian groups

A Fourier series on a compact abelian group writes a function as a sum of multiples of characters, which are the continuous homomorphisms
from the group to the unit circle, just as a classical Fourier series writes a periodic function as a sum of waves. For example, the
characters of the circle $\mathbb{R}/\mathbb{Z}$ are the functions $t\mapsto e^{2\pi int}$ with an integer $n$, and the tent function, whose
value is $1-2|t|$ for $|t|\le\frac12$, is the sum

$$
\frac12+\frac4{\pi^2}\sum_{j\geq1\text{ odd}}\frac{\cos(2\pi jt)}{j^2}
$$

of its Fourier series. All its Fourier coefficients are nonnegative, and their sum is the value $1$ of the function at $0$.

This page contains, as its main results, the density of the trigonometric polynomials ({prf:ref}`thm-trigonometric-polynomials-dense`); the
theorem that a measure is determined by its Fourier–Stieltjes transform ({prf:ref}`cor-uniqueness-fourier-stieltjes`); the theorem that the
characters form an orthonormal basis, with Parseval's identity ({prf:ref}`thm-parseval-compact-abelian-group`); the properties of the Banach
algebra of the absolutely convergent Fourier series ({prf:ref}`prop-absolutely-convergent-fourier-series`); the integrals and the Fourier
coefficients of Riesz products ({prf:ref}`prop-riesz-product`); and Kronecker's approximation theorem for the multiples of a point of a
torus ({prf:ref}`prop-kronecker-approximation-tuples`).

It also contains the definition of the Fourier–Stieltjes transform ({prf:ref}`def-fourier-stieltjes-transform`) and its first properties
({prf:ref}`prop-fourier-coefficients-properties`); the characters and the Haar measure of a torus ({prf:ref}`ex-characters-of-tori`); the
orthogonality of characters ({prf:ref}`lem-orthogonality-of-characters-compact`); the Riemann–Lebesgue lemma
({prf:ref}`cor-riemann-lebesgue-compact-abelian`); the definition of the algebra of the absolutely convergent Fourier series
({prf:ref}`def-absolutely-convergent-fourier-series`); functions with nonnegative Fourier coefficients that vanish off a given neighbourhood
of $0$ ({prf:ref}`lem-positive-definite-bumps`); the Rudin–Shapiro polynomials ({prf:ref}`lem-rudin-shapiro-polynomials`) and continuous
functions whose Fourier series do not converge absolutely ({prf:ref}`cor-absolute-convergence-proper`); the Fejér kernel
({prf:ref}`ex-fejer-kernel`) and an estimate for Fejér means of period one ({prf:ref}`thm-fejer-theorem`); sets without relations of small height
({prf:ref}`def-height-independent-set`, {prf:ref}`prop-height-independent-sets`, and {prf:ref}`rem-degrees-of-independence`); Riesz products
along the powers of an integer ({prf:ref}`ex-riesz-products-powers`); and the elements of a compact abelian group whose multiples are dense
({prf:ref}`prop-dense-multiples-compact-abelian`).

**Conventions.** Compact groups are Hausdorff, and abelian groups are written additively, with the neutral element $0$, except for groups of
characters, in which the operation is the multiplication of functions. We write $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, and $\|t\|$ is the
distance of $t\in\mathbb{T}$ from $0$ in the metric of {prf:ref}`prop-circle-metric`, so that
$\|x+\mathbb{Z}\|=\min_{k\in\mathbb{Z}}|x-k|\le\frac12$ for $x\in\mathbb{R}$. Let $\mathbb{S}=\{z\in\mathbb{C}:|z|=1\}$ and $e(t)=e^{2\pi
ix}$ for $t=x+\mathbb{Z}\in\mathbb{T}$. The map $e\colon\mathbb{T}\to\mathbb{S}$ is an isomorphism of topological groups
({prf:ref}`thm-circle-isomorphism`(1)). A family $(a_i)_{i\in I}$ of complex numbers is *summable* if $\sum_{i\in I}|a_i|<\infty$. Then at
most countably many of its members differ from $0$, and $\sum_{i\in I}a_i$ does not depend on the order and can be computed by summing first
over the parts of any partition of $I$. An empty sum is $0$ and an empty product is $1$. Functions have complex values unless something else
is said, $\|f\|_\infty$ is the supremum of $|f|$ if $f$ is continuous, and $\mathbf{1}_A$ is the indicator function of a set $A$.

(sec-fourier-coefficients-compact-abelian)=
## Characters and Fourier coefficients

:::{prf:definition} Fourier–Stieltjes transform
:label: def-fourier-stieltjes-transform

Let $G$ be a compact Hausdorff abelian group, and let $m$ be its normalised Haar measure, that is, the only Haar measure with $m(G)=1$.

1. On this page a *character* of $G$ is a continuous homomorphism $\chi\colon G\to\mathbb{S}$. The characters form an abelian group
   $\widehat G$ with the multiplication of functions. Its neutral element is the constant function $1$, and the inverse of $\chi$ is the
   complex conjugate $\overline\chi$. The map that sends a continuous homomorphism $\xi\colon G\to\mathbb{T}$ to $x\mapsto e(\xi(x))$ is an
   isomorphism of the dual group of {prf:ref}`def-dual-group` onto $\widehat G$. The dual group of a compact group is discrete
   ({prf:ref}`prop-dual-group-properties`), and so we regard $\widehat G$ as a discrete group.
1. A *trigonometric polynomial* on $G$ is a function $\sum_{\chi\in F}a_\chi\chi$ with a finite set $F\subseteq\widehat G$ and complex
   numbers $a_\chi$.
1. A *regular complex Borel measure* on $G$ is a complex measure $\mu$ on the Borel sets of $G$ whose variation $|\mu|$ is regular
   ({prf:ref}`def-regular-measure`), and $\|\mu\|=|\mu|(G)$. The *Fourier–Stieltjes transform* of $\mu$ is the function

   $$
     \widehat\mu\colon\widehat G\to\mathbb{C},\qquad\widehat\mu(\chi)=\int_G\overline\chi\,d\mu .
   $$
1. The *Fourier coefficients* of a function $f\in L^1(m)$ are the numbers $\widehat f(\chi)=\int_Gf\overline\chi\,dm$ with $\chi\in\widehat
   G$. The *Fourier series* of $f$ is the formal series $\sum_{\chi\in\widehat G}\widehat f(\chi)\chi$. The definition says nothing about
   its convergence.
1. For regular complex Borel measures $P$ and $Q$ on $G$ let

   $$
     \Delta(P,Q)=\sup_{\chi\in\widehat G}\Bigl|\int_G\chi\,dP-\int_G\chi\,dQ\Bigr| .
   $$
:::

Every finite measure is a complex measure and is its own variation. So the definition covers the regular Borel probability measures, and in
particular $m$. A character is a bounded continuous function, so that all these integrals exist.

:::{prf:proposition} First properties of Fourier coefficients
:label: prop-fourier-coefficients-properties

Let $G$ be a compact Hausdorff abelian group with normalised Haar measure $m$.

1. If $\mu$ is a regular complex Borel measure on $G$, then $\widehat\mu(1)=\mu(G)$ and $|\widehat\mu(\chi)|\le\|\mu\|$ for every
   $\chi\in\widehat G$. If $P$ and $Q$ are regular complex Borel measures on $G$, then so is $P-Q$, and

   $$
     \Delta(P,Q)=\sup_{\chi\in\widehat G}|\widehat P(\chi)-\widehat Q(\chi)|\le\|P-Q\| .
   $$
1. If $f\in L^1(m)$, then the measure $fm$ with the density $f$ is a regular complex Borel measure, $\|fm\|=\int|f|\,dm$, and
   $\widehat{fm}=\widehat f$. In particular $|\widehat f(\chi)|\le\int|f|\,dm$ for every $\chi\in\widehat G$.
1. Let $f\in L^1(m)$, $a\in G$, and $\psi\in\widehat G$. The functions $x\mapsto f(x+a)$, $\psi f$, $\overline f$, and $x\mapsto f(-x)$
   belong to $L^1(m)$, and their Fourier coefficients at $\chi\in\widehat G$ are, in this order,

   $$
     \chi(a)\widehat f(\chi),\qquad\widehat f(\overline\psi\chi),\qquad\overline{\widehat f(\overline\chi)},\qquad\widehat f(\overline\chi) .
   $$
:::

:::{prf:proof}
(1) The first equation is the definition for $\chi=1$. By {prf:ref}`cor-integrals-for-complex-measures`(3), applied with the set $G$ and the
function $\overline\chi$, whose absolute value is $1$, we have $|\widehat\mu(\chi)|\le|\mu|(G)$. The regular complex Borel measures on $G$
form a vector space, which is identified with the dual space of $C(G,\mathbb{C})$ in {prf:ref}`thm-riesz-representation`. So $P-Q$ is
regular. When $\chi$ runs through $\widehat G$, so does $\overline\chi$. This gives the equation for $\Delta(P,Q)$, and the inequality is
the first part for $\mu=P-Q$.

(2) By {prf:ref}`prop-complex-densities`(2) the variation of $fm$ is $|f|m$, and $\|fm\|=\int|f|\,dm$. We show that $|f|m$ is regular. Let
$A\subseteq G$ be a Borel set and let $\varepsilon>0$. By the dominated convergence theorem ({prf:ref}`thm-dominated-convergence`) there is
an integer $n\geq1$ with $\int(|f|-\min(|f|,n))\,dm<\frac\varepsilon2$. The Haar measure $m$ is regular ({prf:ref}`def-haar-measure`), so by
{prf:ref}`prop-regular-measures`(2) there are a compact set $K$ and an open set $U$ with $K\subseteq A\subseteq U$ and $m(U\setminus
K)<\frac\varepsilon{2n}$. Then

$$
\int_{U\setminus K}|f|\,dm\le\int(|f|-\min(|f|,n))\,dm+n\,m(U\setminus K)<\varepsilon .
$$

So the finite measure $|f|m$ is inner regular, and by {prf:ref}`prop-regular-measures`(3) it is regular. Let $h$ be a Borel function with
$|h|=1$ and $h|f|=f$, for instance $h=f/|f|$ where $f\neq0$ and $h=1$ elsewhere. Since $|fm|=|f|m$, we have $fm=h|fm|$. By
{prf:ref}`cor-integrals-for-complex-measures`(1) and {prf:ref}`thm-integration-with-density`(2), $\int g\,d(fm)=\int gh\,d(|f|m)=\int
gh|f|\,dm=\int gf\,dm$ for every bounded Borel function $g$. For $g=\overline\chi$ this is $\widehat{fm}(\chi)=\widehat f(\chi)$, and the
last claim follows from (1).

(3) The measure $m$ is invariant under translations and under $x\mapsto-x$ ({prf:ref}`prop-haar-measure-compact-abelian`(1)), and so are the
integrals with respect to $m$ ({prf:ref}`prop-integrals-for-derived-measures`(1)). So the four functions are integrable, and

$$
\int f(x+a)\overline{\chi(x)}\,dm(x)=\int f(x)\overline{\chi(x-a)}\,dm(x)=\chi(a)\widehat f(\chi)
$$

and

$$
\int f(-x)\overline{\chi(x)}\,dm(x)=\int f(x)\chi(x)\,dm(x)=\widehat f(\overline\chi) .
$$

Moreover $\int\psi f\overline\chi\,dm=\int f\,\overline{\overline\psi\chi}\,dm$ and $\int\overline f\,\overline\chi\,dm=\overline{\int
f\chi\,dm}$.
:::

:::{prf:example} Characters and Haar measure of a torus
:label: ex-characters-of-tori

Let $d\geq1$ be an integer.

1. For $n=(n_1,\dots,n_d)\in\mathbb{Z}^d$ and $x=(x_1,\dots,x_d)\in\mathbb{T}^d$ let $n\cdot x=n_1x_1+\dots+n_dx_d\in\mathbb{T}$. The map
   that sends $n$ to the function $x\mapsto e(n\cdot x)$ is an isomorphism of $\mathbb{Z}^d$ onto $\widehat{\mathbb{T}^d}$.
1. The normalised Haar measure of $\mathbb{T}^d$ is the image of Lebesgue measure on $[0,1)^d$ under the canonical map
   $q\colon\mathbb{R}^d\to\mathbb{T}^d$. So the Fourier coefficients of $f\in L^1(\mathbb{T}^d)$ are the numbers

   $$
     \widehat f(n)=\int_{[0,1)^d}f(q(t))e^{-2\pi i(n_1t_1+\dots+n_dt_d)}\,dt\qquad(n\in\mathbb{Z}^d),
   $$

   where $\widehat f(n)$ is written for the coefficient at the character $x\mapsto e(n\cdot x)$.
:::

:::{prf:proof}
(1) Each function $\chi_n(x)=e(n\cdot x)$ is a character, and $\chi_n\chi_{n'}=\chi_{n+n'}$. For $1\le i\le d$ let
$\iota_i\colon\mathbb{T}\to\mathbb{T}^d$ be the homomorphism that puts $t$ in the $i$-th place and $0$ in the others. If $\chi_n=1$, then
$e(n_it)=1$ for every $t\in\mathbb{T}$. If $n_i\neq0$, this is false for the class $t$ of $\frac1{2n_i}$. So $n=0$, and the map is
injective. Let $\chi$ be a character of $\mathbb{T}^d$. Then $e^{-1}\circ\chi\circ\iota_i$ is a continuous endomorphism of $\mathbb{T}$, and
by {prf:ref}`ex-dual-groups` it is the multiplication by an integer $n_i$. Since $x=\sum_i\iota_i(x_i)$, we get
$\chi(x)=\prod_ie(n_ix_i)=\chi_n(x)$ with $n=(n_1,\dots,n_d)$.

(2) Let $\lambda$ be Lebesgue measure on $\mathbb{R}^d$, let $C=[0,1)^d$, and for a Borel set $A\subseteq\mathbb{T}^d$ let
$m'(A)=\lambda(q^{-1}(A)\cap C)$. This is a Borel measure on $\mathbb{T}^d$ with $m'(\mathbb{T}^d)=1$. The group $\mathbb{T}^d$ is compact,
as the image of $[0,1]^d$ under $q$, and it is metrizable by {prf:ref}`prop-circle-metric`(1). So $m'$ is regular by
{prf:ref}`thm-riesz-representation`. Let $a\in\mathbb{R}^d$ and $B=q^{-1}(A)$. Then $B+n=B$ for all $n\in\mathbb{Z}^d$, and $\mathbb{R}^d$
is the disjoint union of the cubes $C-a+n$, as well as of the cubes $C+n$, with $n\in\mathbb{Z}^d$. Since $\lambda$ is invariant under
translations ({prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2)),

$$
\begin{aligned}
m'(A+q(a))&=\lambda((B+a)\cap C)=\lambda(B\cap(C-a))=\sum_n\lambda(B\cap(C-a)\cap(C-n))\\
&=\sum_n\lambda(B\cap(C-a+n)\cap C)=\lambda(B\cap C)=m'(A) .
\end{aligned}
$$

So $m'$ is a Haar measure of total mass $1$, and it is the normalised Haar measure by {prf:ref}`prop-haar-measure-compact-abelian`(2). The
formula for $\widehat f(n)$ is the formula for integrals with respect to an image measure
({prf:ref}`prop-integrals-for-derived-measures`(1)).
:::

:::{prf:lemma} Orthogonality of characters
:label: lem-orthogonality-of-characters-compact

Let $G$ be a compact Hausdorff abelian group with normalised Haar measure $m$.

1. We have $\int_G1\,dm=1$, and $\int_G\chi\,dm=0$ for every $\chi\in\widehat G$ with $\chi\neq1$.
1. The characters of $G$ form an orthonormal family in the Hilbert space $L^2(m)$ with the inner product $\langle f,g\rangle=\int f\overline
   g\,dm$.
1. Let $p=\sum_{\chi\in F}a_\chi\chi$ with a finite set $F\subseteq\widehat G$ and complex numbers $a_\chi$. Then $\widehat p(\chi)=a_\chi$
   for $\chi\in F$ and $\widehat p(\chi)=0$ for $\chi\in\widehat G\setminus F$, and $\int|p|^2\,dm=\sum_{\chi\in F}|a_\chi|^2$. In
   particular, distinct characters are linearly independent.
:::

:::{prf:proof}
(1) If $\chi\neq1$, then there is $a\in G$ with $\chi(a)\neq1$. The invariance of $m$ gives
$\int\chi(x)\,dm(x)=\int\chi(x+a)\,dm(x)=\chi(a)\int\chi(x)\,dm(x)$, and so $\int\chi\,dm=0$.

(2) For $\chi,\psi\in\widehat G$ the function $\chi\overline\psi$ is a character, and it is $1$ if and only if $\chi=\psi$. So
$\langle\chi,\psi\rangle=\int\chi\overline\psi\,dm$ is $1$ for $\chi=\psi$ and $0$ for $\chi\neq\psi$ by (1).

(3) By (2) we have $\widehat p(\chi)=\langle p,\chi\rangle=\sum_{\psi\in F}a_\psi\langle\psi,\chi\rangle$, which is $a_\chi$ for $\chi\in F$
and $0$ otherwise, and $\langle p,p\rangle=\sum_{\chi,\psi\in F}a_\chi\overline{a_\psi}\langle\chi,\psi\rangle=\sum_{\chi\in F}|a_\chi|^2$.
:::

(sec-density-and-parseval-compact-abelian)=
## Density, uniqueness, and Parseval's identity

:::{prf:theorem} Density of the trigonometric polynomials
:label: thm-trigonometric-polynomials-dense

Let $G$ be a compact Hausdorff abelian group.

1. The trigonometric polynomials form a self-adjoint subalgebra of $C(G,\mathbb{C})$ that contains the constant functions and is dense for
   the supremum norm.
1. Let $f\colon G\to\mathbb{R}$ be continuous, and let $\varepsilon>0$. There is a trigonometric polynomial $p$ with real values and
   $\|f-p\|_\infty<\varepsilon$. If $f\geq0$, then $p$ can be chosen with $p\geq0$.
1. Let $\mu$ be a finite regular Borel measure on $G$, for example the Haar measure, and let $1\le p<\infty$. The trigonometric polynomials
   are dense in $L^p(\mu)$.
:::

:::{prf:proof}
(1) Products and complex conjugates of characters are characters, so the trigonometric polynomials form a self-adjoint subalgebra. It
contains the character $1$ and thus vanishes nowhere. The continuous homomorphisms $\xi\colon G\to\mathbb{T}$ separate the points of $G$
({prf:ref}`thm-characters-separate-points`), and $e$ is injective, so the characters $e\circ\xi$ separate the points of $G$. The density is
the Stone–Weierstrass theorem ({prf:ref}`thm-stone-weierstrass-complex`).

(2) By (1) there is a trigonometric polynomial $q$ with $\|f-q\|_\infty<\varepsilon$. Its real part $p=\frac12(q+\overline q)$ is a
trigonometric polynomial, and $|f-p|=|\operatorname{Re}(f-q)|\le|f-q|$. If $f\geq0$, we apply this to $f+\frac\varepsilon2$ and
$\frac\varepsilon2$ in the place of $f$ and $\varepsilon$. The result is a real trigonometric polynomial $p$ with
$\|f+\frac\varepsilon2-p\|_\infty<\frac\varepsilon2$. Then $p>f\geq0$ and $\|f-p\|_\infty<\varepsilon$.

(3) By {prf:ref}`prop-regular-measures`(2) the measure $\mu$ satisfies the assumption of {prf:ref}`thm-density-continuous-functions`(2).
Since $G$ is compact, the continuous functions on $G$ are dense in $L^p(\mu)$. For a continuous function $f$ and a trigonometric polynomial
$q$ we have $\|f-q\|_{L^p(\mu)}\le\mu(G)^{1/p}\|f-q\|_\infty$, and by (1) the right side can be made as small as we like.
:::

:::{prf:corollary} Uniqueness of Fourier–Stieltjes transforms
:label: cor-uniqueness-fourier-stieltjes

Let $G$ be a compact Hausdorff abelian group with normalised Haar measure $m$.

1. If $\mu$ and $\nu$ are regular complex Borel measures on $G$ with $\widehat\mu=\widehat\nu$, then $\mu=\nu$. So $\Delta$ is a metric on
   the set of the regular complex Borel measures on $G$.
1. If $f,g\in L^1(m)$ and $\widehat f=\widehat g$, then $f=g$ almost everywhere. If moreover $f$ and $g$ are continuous, then $f(x)=g(x)$
   for every $x\in G$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-fourier-coefficients-properties`(1) the measure $\lambda=\mu-\nu$ is a regular complex Borel measure, and
$\widehat\lambda=0$. Since every character is the complex conjugate of a character, $\int p\,d\lambda=0$ for every trigonometric polynomial
$p$. The functional $f\mapsto\int f\,d\lambda$ is continuous on $C(G,\mathbb{C})$, and the trigonometric polynomials are dense
({prf:ref}`thm-trigonometric-polynomials-dense`(1)). So $\int f\,d\lambda=0$ for all $f\in C(G,\mathbb{C})$, and $\lambda=0$ by
{prf:ref}`thm-riesz-representation`. The numbers $\Delta(P,Q)$ are finite by {prf:ref}`prop-fourier-coefficients-properties`(1), and
$\Delta$ is symmetric and satisfies the triangle inequality. By what we have proved, $\Delta(P,Q)=0$ only for $P=Q$.

(2) By {prf:ref}`prop-fourier-coefficients-properties`(2) the measures $fm$ and $gm$ are regular and have the same transform. By (1) they
are equal, and by {prf:ref}`prop-complex-densities`(3) $f=g$ almost everywhere. If $f$ and $g$ are continuous, then the set $\{f\neq g\}$ is
open and has measure $0$, and so it is empty by {prf:ref}`prop-haar-measure-properties`(1).
:::

:::{prf:corollary} Riemann–Lebesgue lemma
:label: cor-riemann-lebesgue-compact-abelian

Let $G$ be a compact Hausdorff abelian group with normalised Haar measure $m$, let $f\in L^1(m)$, and let $\varepsilon>0$. Then $|\widehat
f(\chi)|<\varepsilon$ for all but finitely many $\chi\in\widehat G$. In particular, $\widehat f(\chi)\neq0$ for at most countably many
$\chi$.
:::

:::{prf:proof}
By {prf:ref}`thm-trigonometric-polynomials-dense`(3) there is a trigonometric polynomial $p$ with $\int|f-p|\,dm<\varepsilon$. By
{prf:ref}`prop-fourier-coefficients-properties`(2) we have $|\widehat f(\chi)-\widehat p(\chi)|<\varepsilon$ for every $\chi$, and by
{prf:ref}`lem-orthogonality-of-characters-compact`(3) $\widehat p(\chi)=0$ for all but finitely many $\chi$. The last claim follows with
$\varepsilon=\frac1k$ for $k=1,2,\dots$.
:::

:::{prf:theorem} Parseval's identity on compact abelian groups
:label: thm-parseval-compact-abelian-group

Let $G$ be a compact Hausdorff abelian group with normalised Haar measure $m$. The characters of $G$ form an orthonormal basis of the
Hilbert space $L^2(m)$. In more detail, the following statements hold.

1. Every $f\in L^2(m)$ is the sum of its Fourier series $\sum_{\chi\in\widehat G}\widehat f(\chi)\chi$, which converges unconditionally in
   $L^2(m)$.
1. For $f,g\in L^2(m)$ we have

   $$
     \int_G|f|^2\,dm=\sum_{\chi\in\widehat G}|\widehat f(\chi)|^2\qquad\text{and}\qquad
     \int_Gf\overline g\,dm=\sum_{\chi\in\widehat G}\widehat f(\chi)\overline{\widehat g(\chi)},
   $$

   where the family on the right side is summable.
1. The map $f\mapsto\widehat f$ is an isometric isomorphism of $L^2(m)$ onto $\ell^2(\widehat G)$.
1. For $f,g\in L^2(m)$ the product $fg$ belongs to $L^1(m)$, and

   $$
     \widehat{fg}(\chi)=\sum_{\psi\in\widehat G}\widehat f(\psi)\widehat g(\overline\psi\chi)\qquad(\chi\in\widehat G) .
   $$
:::

:::{prf:proof}
The characters form an orthonormal family by {prf:ref}`lem-orthogonality-of-characters-compact`(2), and its linear span, which is the space
of the trigonometric polynomials, is dense in $L^2(m)$ by {prf:ref}`thm-trigonometric-polynomials-dense`(3). So they form an orthonormal
basis. Since $m(G)=1$, Hölder's inequality ({prf:ref}`thm-lp-spaces`(1)) gives $L^2(m)\subseteq L^1(m)$, and $\langle f,\chi\rangle=\widehat
f(\chi)$. Hence (1), (2), and (3) are items (4), (5), and (6) and the last part of {prf:ref}`thm-orthonormal-basis-characterisation`. The
family in (2) is summable by Hölder's inequality for sums.

(4) By Hölder's inequality $fg\in L^1(m)$. Let $h=\overline g\chi\in L^2(m)$. By {prf:ref}`prop-fourier-coefficients-properties`(3),

$$
\widehat h(\psi)=\widehat{\overline g}(\overline\chi\psi)=\overline{\widehat g(\overline\psi\chi)} .
$$

By (2) we get $\widehat{fg}(\chi)=\int f\overline h\,dm=\sum_\psi\widehat f(\psi)\overline{\widehat h(\psi)} =\sum_\psi\widehat
f(\psi)\widehat g(\overline\psi\chi)$.
:::

(sec-absolutely-convergent-fourier-series)=
## Absolutely convergent Fourier series

:::{prf:definition} Absolutely convergent Fourier series
:label: def-absolutely-convergent-fourier-series

Let $G$ be a compact Hausdorff abelian group. Then $A(G)$ is the set of the continuous functions $f\colon G\to\mathbb{C}$ with

$$
\|f\|_{A(G)}=\sum_{\chi\in\widehat G}|\widehat f(\chi)|<\infty .
$$

We also write $\|f\|_A$ for $\|f\|_{A(G)}$. The space $A(G)$ is called the *Fourier algebra* of $G$, or the algebra of the *absolutely
convergent Fourier series*.
:::

:::{prf:proposition} The algebra of the absolutely convergent Fourier series
:label: prop-absolutely-convergent-fourier-series

Let $G$ be a compact Hausdorff abelian group with normalised Haar measure $m$.

1. Let $(a_\chi)_{\chi\in\widehat G}$ be a summable family of complex numbers. The series $\sum_\chi a_\chi\chi(x)$ converges absolutely and
   uniformly in $x\in G$. Its sum $f$ belongs to $A(G)$, and $\widehat f(\chi)=a_\chi$ for every $\chi\in\widehat G$. Conversely, every
   $f\in A(G)$ is the sum of its Fourier series: $f(x)=\sum_\chi\widehat f(\chi)\chi(x)$ for every $x\in G$. So $f\mapsto\widehat f$ is a
   linear bijection of $A(G)$ onto $\ell^1(\widehat G)$ that preserves the norms.
1. With the multiplication of functions and the norm $\|\cdot\|_A$, the space $A(G)$ is a commutative Banach algebra with the unit $1$. For
   $f,g\in A(G)$ and $\chi\in\widehat G$ we have

   $$
     \|f\|_\infty\le\|f\|_A,\qquad\|fg\|_A\le\|f\|_A\|g\|_A,\qquad
     \widehat{fg}(\chi)=\sum_{\psi\in\widehat G}\widehat f(\psi)\widehat g(\overline\psi\chi) .
   $$

   The trigonometric polynomials form a dense subalgebra of $A(G)$.
1. If $f\in A(G)$, $a\in G$, and $\psi\in\widehat G$, then the functions $\overline f$, $x\mapsto f(x+a)$, $x\mapsto f(-x)$, and $\psi f$
   belong to $A(G)$ and have the same norm $\|\cdot\|_A$ as $f$. The real part of $f$ belongs to $A(G)$, and its norm is at most $\|f\|_A$.
1. Let $G'$ be a compact Hausdorff abelian group, let $\varphi\colon G\to G'$ be a continuous homomorphism, and let $h\in A(G')$. Then
   $h\circ\varphi\in A(G)$, $\|h\circ\varphi\|_{A(G)}\le\|h\|_{A(G')}$, and

   $$
     \widehat{h\circ\varphi}(\chi)=\sum_{\psi\in\widehat{G'},\ \psi\circ\varphi=\chi}\widehat h(\psi)\qquad(\chi\in\widehat G) .
   $$
1. If $f\in A(G)$ and $\widehat f(\chi)\geq0$ for every $\chi\in\widehat G$, then $\|f\|_A=f(0)=\|f\|_\infty$.
1. If $f\in A(G)$ and $\mu$ is a regular complex Borel measure on $G$, then

   $$
     \int_Gf\,d\mu=\sum_{\chi\in\widehat G}\widehat f(\chi)\int_G\chi\,d\mu,\qquad
     \Bigl|\int_Gf\,d\mu\Bigr|\le\|f\|_A\sup_{\chi\in\widehat G}|\widehat\mu(\chi)| .
   $$

   If $P$ and $Q$ are regular complex Borel measures on $G$, then $\bigl|\int f\,dP-\int f\,dQ\bigr|\le\|f\|_A\,\Delta(P,Q)$. If moreover
   $P(G)=Q(G)$, then $\bigl|\int f\,dP-\int f\,dQ\bigr|\le(\|f\|_A-|\widehat f(1)|)\,\Delta(P,Q)$.
:::

:::{prf:proof}
(1) If $F\subseteq\widehat G$ is finite, then $|\sum_{\chi\notin F}a_\chi\chi(x)|\le\sum_{\chi\notin F}|a_\chi|$ for every $x$, and the
right side is arbitrarily small for suitable $F$. So the series converges uniformly, and its sum $f$ is continuous. By the uniform
convergence we can integrate the series for $f\overline\psi$ term by term, and {prf:ref}`lem-orthogonality-of-characters-compact`(2) gives
$\widehat f(\psi)=\sum_\chi a_\chi\int\chi\overline\psi\,dm=a_\psi$ for $\psi\in\widehat G$. So $f\in A(G)$. Conversely let $f\in A(G)$. By
what we have proved, the sum $g$ of the series $\sum_\chi\widehat f(\chi)\chi$ is a continuous function with $\widehat g=\widehat f$. By
{prf:ref}`cor-uniqueness-fourier-stieltjes`(2) we have $g(x)=f(x)$ for every $x$. The map $f\mapsto\widehat f$ is linear, by definition it
preserves the norms, and it is onto $\ell^1(\widehat G)$ by the first part.

(2) By (1) the space $A(G)$ is a Banach space, since $\ell^1(\widehat G)$ is one, and $|f(x)|\le\sum_\chi|\widehat f(\chi)|$ for $x\in G$.
For $f,g\in A(G)$ the family $(\widehat f(\psi)\widehat g(\psi'))_{\psi,\psi'\in\widehat G}$ is summable, and the sum of the absolute values
of its members is $\|f\|_A\|g\|_A$. Let $b_\chi=\sum_\psi\widehat f(\psi)\widehat g(\overline\psi\chi)$ for $\chi\in\widehat G$. We sum
first over the pairs with a fixed product $\psi\psi'=\chi$ and obtain $\sum_\chi|b_\chi|\le\|f\|_A\|g\|_A$ and

$$
f(x)g(x)=\sum_{\psi,\psi'}\widehat f(\psi)\widehat g(\psi')(\psi\psi')(x)=\sum_\chi b_\chi\chi(x)\qquad(x\in G) .
$$

By (1) $fg\in A(G)$ and $\widehat{fg}(\chi)=b_\chi$. The constant function $1$ is a character and has the norm $1$. If $f\in A(G)$ and
$F\subseteq\widehat G$ is finite, then by (1) $\|f-\sum_{\chi\in F}\widehat f(\chi)\chi\|_A=\sum_{\chi\notin F}|\widehat f(\chi)|$, and this
is arbitrarily small for suitable $F$.

(3) By {prf:ref}`prop-fourier-coefficients-properties`(3) the absolute values of the Fourier coefficients of the four functions are the
numbers $|\widehat f(\chi)|$ in another order. For the real part $\frac12(f+\overline f)$ we use the triangle inequality.

(4) The functions $\psi\circ\varphi$ with $\psi\in\widehat{G'}$ are characters of $G$. Let $c_\chi=\sum_{\psi\circ\varphi=\chi}\widehat
h(\psi)$ for $\chi\in\widehat G$. Then $\sum_\chi|c_\chi|\le\|h\|_{A(G')}$, and by (1), applied to $h$,

$$
h(\varphi(x))=\sum_{\psi\in\widehat{G'}}\widehat h(\psi)(\psi\circ\varphi)(x)=\sum_{\chi\in\widehat G}c_\chi\chi(x)\qquad(x\in G) .
$$

By (1) for $G$ we get $h\circ\varphi\in A(G)$ and $\widehat{h\circ\varphi}(\chi)=c_\chi$.

(5) By (1), $f(0)=\sum_\chi\widehat f(\chi)=\|f\|_A$, and $f(0)\le\|f\|_\infty\le\|f\|_A$ by (2).

(6) The series $f=\sum_\chi\widehat f(\chi)\chi$ converges uniformly, and $|\int g\,d\mu|\le\|g\|_\infty\|\mu\|$ for continuous functions
$g$ by {prf:ref}`cor-integrals-for-complex-measures`(1). So it can be integrated term by term. The numbers $\int\chi\,d\mu$ are the numbers
$\widehat\mu(\overline\chi)$, which gives the estimate. For $\mu=P-Q$ it is the third claim. If $P(G)=Q(G)$, then the term with $\chi=1$ in
the sum for $\int f\,d(P-Q)$ is $0$, and the sum of the other terms is at most $\sum_{\chi\neq1}|\widehat f(\chi)|\,\Delta(P,Q)$ in absolute
value.
:::

The next lemma gives functions in $A(G)$ of norm $1$ that are concentrated near $0$. They are normalised autocorrelations of indicator
functions. On the circle one obtains the tent functions.

:::{prf:lemma} Bumps with nonnegative Fourier coefficients
:label: lem-positive-definite-bumps

Let $G$ be a compact Hausdorff abelian group with normalised Haar measure $m$.

1. Let $V\subseteq G$ be a Borel set with $m(V)>0$, and let $k(x)=m(V\cap(V+x))/m(V)$ for $x\in G$. Then $k\in A(G)$. For all $x\in G$ we
   have $0\le k(x)\le1$ and $k(-x)=k(x)$. Moreover $k(0)=1$, and $k(x)=0$ if $x$ does not belong to the set $V-V=\{v-w:v,w\in V\}$. The
   Fourier coefficients are

   $$
     \widehat k(\chi)=\frac{|\widehat{\mathbf{1}_V}(\chi)|^2}{m(V)}\geq0\qquad(\chi\in\widehat G),
   $$

   so that $\widehat k(1)=m(V)$, and $\|k\|_A=\sum_{\chi\in\widehat G}\widehat k(\chi)=1$.
1. For every neighbourhood $U$ of $0$ in $G$ there is a function $k\in A(G)$ with $0\le k\le1$, $k(0)=1$, $k(x)=0$ for $x\in G\setminus U$,
   $\widehat k(\chi)\geq0$ for all $\chi\in\widehat G$, $\widehat k(1)>0$, and $\|k\|_A=1$.
1. Let $0<\delta\le\frac12$, and let $\tau_\delta(t)=\max(0,1-\|t\|/\delta)$ for $t\in\mathbb{T}$. Then $\tau_\delta\in A(\mathbb{T})$,
   $\|\tau_\delta\|_A=1$, and

   $$
     \widehat{\tau_\delta}(0)=\delta,\qquad\widehat{\tau_\delta}(j)=\frac1\delta\Bigl(\frac{\sin(\pi j\delta)}{\pi j}\Bigr)^2\geq0\quad
     (j\in\mathbb{Z}\setminus\{0\}) .
   $$
1. Let $0<\delta\le\frac12$, let $d\geq1$, let $\theta_1,\dots,\theta_d\colon G\to\mathbb{T}$ be continuous homomorphisms, and let
   $h(x)=\prod_{l=1}^d\tau_\delta(\theta_l(x))$ for $x\in G$. Then $h\in A(G)$, $0\le h\le1$, $h(0)=1$, $h(x)=0$ unless
   $\|\theta_l(x)\|<\delta$ for every $l$, all Fourier coefficients of $h$ are nonnegative, $\|h\|_A=1$, and $\widehat h(1)\geq\delta^d$. If
   $G=\mathbb{T}^d$ and $\theta_1,\dots,\theta_d$ are the coordinates, then $\widehat h(n)=\prod_{l=1}^d\widehat{\tau_\delta}(n_l)$ for
   $n\in\mathbb{Z}^d$, and in particular $\widehat h(0)=\delta^d$.
:::

:::{prf:proof}
(1) Let $g=\mathbf{1}_V$ and $x\in G$. The indicator function of $V+x$ is $y\mapsto g(y-x)$, and by
{prf:ref}`prop-fourier-coefficients-properties`(3) its Fourier coefficients are the numbers $\overline{\chi(x)}\,\widehat g(\chi)$. By
{prf:ref}`thm-parseval-compact-abelian-group`(2),

$$
m(V\cap(V+x))=\int\mathbf{1}_V\overline{\mathbf{1}_{V+x}}\,dm
=\sum_{\chi\in\widehat G}\widehat g(\chi)\,\chi(x)\,\overline{\widehat g(\chi)}=\sum_{\chi\in\widehat G}|\widehat g(\chi)|^2\chi(x),
$$

and $\sum_\chi|\widehat g(\chi)|^2=\int g^2\,dm=m(V)$. We divide by $m(V)$. By {prf:ref}`prop-absolutely-convergent-fourier-series`(1) the
function $k$ belongs to $A(G)$ and has the Fourier coefficients $|\widehat g(\chi)|^2/m(V)$, whose sum is $1$. For $\chi=1$ the coefficient
is $m(V)^2/m(V)=m(V)$. It is clear from the definition that $0\le k\le1$ and $k(0)=1$. Since $m$ is invariant, $m(V\cap(V-x))=m((V+x)\cap
V)$, and so $k(-x)=k(x)$. If $k(x)\neq0$, then there are $v,w\in V$ with $v=w+x$, and $x=v-w\in V-V$.

(2) The map $(x,y)\mapsto x-y$ is continuous. So there is an open neighbourhood $V$ of $0$ with $V-V\subseteq U$, and $m(V)>0$ by
{prf:ref}`prop-haar-measure-properties`(1). The function $k$ of (1) has the desired properties.

(3) We use (1) for the image $V$ of the interval $[-\frac\delta2,\frac\delta2]$ in $\mathbb{T}$ and the description of the Haar measure in
{prf:ref}`ex-characters-of-tori`(2), in which $[0,1)$ can be replaced by any half-open interval of length $1$, because the integrands have
the period $1$. So $m(V)=\delta$. Let $t\in\mathbb{T}$ be the class of $u\in[-\frac12,\frac12]$, so that $\|t\|=|u|$. The class of a number
$s\in[-\frac12,\frac12)$ belongs to $V$ if and only if $|s|\le\frac\delta2$, and to $V+t$ if and only if $|s-u-b|\le\frac\delta2$ for some
$b\in\mathbb{Z}$. If $|s|\le\frac\delta2\le\frac14$ and $b\neq0$, then $|s-u-b|\geq1-\frac14-\frac12=\frac14\geq\frac\delta2$. So for all
but finitely many $s$ the class of $s$ belongs to $V\cap(V+t)$ if and only if $|s|\le\frac\delta2$ and $|s-u|\le\frac\delta2$. These two
conditions describe an interval of length $\max(0,\delta-|u|)$ or the empty set. Hence
$m(V\cap(V+t))=\max(0,\delta-|u|)=\delta\,\tau_\delta(t)$, and the function $k$ of (1) is $\tau_\delta$. Finally
$\widehat{\mathbf{1}_V}(0)=\delta$, and for $j\neq0$

$$
\widehat{\mathbf{1}_V}(j)=\int_{-\delta/2}^{\delta/2}e^{-2\pi ijs}\,ds=\frac{\sin(\pi j\delta)}{\pi j} .
$$

(4) First let $G=\mathbb{T}^d$, and let $h_0(x)=\prod_l\tau_\delta(x_l)$. By (3) and
{prf:ref}`prop-absolutely-convergent-fourier-series`(1),

$$
h_0(x)=\prod_{l=1}^d\sum_{j\in\mathbb{Z}}\widehat{\tau_\delta}(j)e(jx_l)
=\sum_{n\in\mathbb{Z}^d}\Bigl(\prod_{l=1}^d\widehat{\tau_\delta}(n_l)\Bigr)e(n\cdot x),
$$

and the family of the coefficients is summable, because it is the family of the products of the members of $d$ summable families. By
{prf:ref}`prop-absolutely-convergent-fourier-series`(1) the numbers $\prod_l\widehat{\tau_\delta}(n_l)\geq0$ are the Fourier coefficients of
$h_0$. In the general case $h=h_0\circ\theta$ with the continuous homomorphism $\theta=(\theta_1,\dots,\theta_d)\colon G\to\mathbb{T}^d$. By
{prf:ref}`prop-absolutely-convergent-fourier-series`(4) $h\in A(G)$, its Fourier coefficients are sums of Fourier coefficients of $h_0$ and
hence nonnegative, and $\widehat h(1)\geq\widehat{h_0}(0)=\delta^d$, because the trivial character of $\mathbb{T}^d$ is one of the
characters $\psi$ with $\psi\circ\theta=1$. By {prf:ref}`prop-absolutely-convergent-fourier-series`(5) $\|h\|_A=h(0)=1$. The remaining
claims hold by the definition of $\tau_\delta$.
:::

For example, $\tau_{1/8}(t)=\max(0,1-8\|t\|)$ has the constant term $\widehat{\tau_{1/8}}(0)=\frac18$. The function $\tau_{1/2}$ is the tent
function at the beginning of this page.

:::{prf:lemma} Rudin–Shapiro polynomials
:label: lem-rudin-shapiro-polynomials

Let $G$ be a compact Hausdorff abelian group with normalised Haar measure $m$, and let $z\in\widehat G$. Let $P_0=Q_0=1$ and

$$
P_{k+1}=P_k+z^{2^k}Q_k,\qquad Q_{k+1}=P_k-z^{2^k}Q_k\qquad(k\geq0) .
$$

For every integer $k\geq0$ the following statements hold.

1. There are $\varepsilon_j,\varepsilon'_j\in\{-1,1\}$ for $0\le j<2^k$ with $P_k=\sum_{j=0}^{2^k-1}\varepsilon_jz^j$ and
   $Q_k=\sum_{j=0}^{2^k-1}\varepsilon'_jz^j$.
1. We have $|P_k(x)|^2+|Q_k(x)|^2=2^{k+1}$ for every $x\in G$. So $\|P_k\|_\infty\le2^{(k+1)/2}$ and $\|Q_k\|_\infty\le2^{(k+1)/2}$.
1. Suppose that the characters $z^j$ with $0\le j<2^k$ are pairwise distinct. This holds if $z$ has infinite order in $\widehat G$, or if
   its order is at least $2^k$. Let $R$ be one of the polynomials $P_k$ and $Q_k$. Then $\widehat R(z^j)\in\{-1,1\}$ for $0\le j<2^k$, and
   $\widehat R$ is $0$ at all other characters. Moreover

   $$
     \int_G|R|^2\,dm=2^k\qquad\text{and}\qquad\|R\|_A=2^k\geq2^{(k-1)/2}\|R\|_\infty .
   $$
:::

:::{prf:proof}
(1) This holds for $k=0$. If it holds for $k$, then the polynomials $\pm z^{2^k}Q_k$ are sums of the characters $z^j$ with $2^k\le
j<2^{k+1}$ and with coefficients in $\{-1,1\}$, and so it holds for $k+1$.

(2) This holds for $k=0$. For complex numbers $a$ and $b$ we have $|a+b|^2+|a-b|^2=2|a|^2+2|b|^2$. We use this for $a=P_k(x)$ and
$b=z(x)^{2^k}Q_k(x)$, where $|b|=|Q_k(x)|$, and obtain $|P_{k+1}(x)|^2+|Q_{k+1}(x)|^2=2(|P_k(x)|^2+|Q_k(x)|^2)$.

(3) If $z^i=z^j$ with $0\le i<j<2^k$, then the order of $z$ divides $j-i$ and is less than $2^k$. The coefficients and the integral follow
from (1) and {prf:ref}`lem-orthogonality-of-characters-compact`(3), and $\|R\|_A$ is the sum of the absolute values of the $2^k$
coefficients. By (2) $2^{(k-1)/2}\|R\|_\infty\le2^{(k-1)/2}2^{(k+1)/2}=2^k$.
:::

:::{prf:corollary} Continuous functions without absolutely convergent Fourier series
:label: cor-absolute-convergence-proper

Let $G$ be a compact Hausdorff abelian group. Suppose that for every integer $n\geq1$ there is an element of $\widehat G$ whose order is
infinite or at least $n$. Then there is no number $c$ with $\|p\|_A\le c\|p\|_\infty$ for all trigonometric polynomials $p$ on $G$, and
there is a continuous function on $G$ that does not belong to $A(G)$. In particular this holds for $G=\mathbb{T}^d$ with $d\geq1$.
:::

:::{prf:proof}
Let $k\geq0$, and let $z\in\widehat G$ be an element whose order is infinite or at least $2^k$. By
{prf:ref}`lem-rudin-shapiro-polynomials`(3) there is a trigonometric polynomial $R\neq0$ with $\|R\|_A\geq2^{(k-1)/2}\|R\|_\infty$. Since
$k$ is arbitrary, there is no number $c$ as in the statement. Suppose that $A(G)=C(G,\mathbb{C})$. This vector space is complete for the
norms $\|\cdot\|_A$ and $\|\cdot\|_\infty$, and $\|f\|_\infty\le\|f\|_A$ ({prf:ref}`prop-absolutely-convergent-fourier-series`(2)). By
{prf:ref}`cor-inverse-mapping`(3) the two norms are equivalent, a contradiction. The group $\widehat{\mathbb{T}^d}\cong\mathbb{Z}^d$
({prf:ref}`ex-characters-of-tori`(1)) has elements of infinite order.
:::

(sec-fejer-kernel-circle)=
## The Fejér kernel

:::{prf:example} Fejér kernel
:label: ex-fejer-kernel

Let $H\geq1$ be an integer, and let

$$
K_H(t)=\frac1H\Bigl|\sum_{j=0}^{H-1}e(jt)\Bigr|^2\qquad(t\in\mathbb{T}) .
$$

1. The function $K_H$ is a trigonometric polynomial with values in $[0,H]$, and

   $$
     K_H(t)=\sum_{|j|<H}\Bigl(1-\frac{|j|}H\Bigr)e(jt)=1+2\sum_{j=1}^{H-1}\Bigl(1-\frac jH\Bigr)\cos(2\pi jt) .
   $$

   So $\int_{\mathbb{T}}K_H\,dm=\widehat{K_H}(0)=1$ and $\widehat{K_H}(1)=\widehat{K_H}(-1)=1-\frac1H$.
1. We have $K_H(0)=H$, and if $t$ is the class of a real number $s\notin\mathbb{Z}$, then $K_H(t)=\frac1H\bigl(\frac{\sin(\pi Hs)}{\sin(\pi
   s)}\bigr)^2$.
:::

:::{prf:proof}
(1) By definition $K_H\geq0$, and $K_H\le\frac1HH^2=H$ by the triangle inequality. Expanding the square gives $HK_H(t)=\sum_{0\le
i,i'<H}e((i-i')t)$, and for $|j|<H$ there are $H-|j|$ pairs $(i,i')$ with $i-i'=j$. The coefficients are the Fourier coefficients by
{prf:ref}`lem-orthogonality-of-characters-compact`(3). For $H=1$ the numbers $\widehat{K_1}(\pm1)=0=1-\frac11$ fit the formula.

(2) Write $K_N^{(2\pi)}$ for the kernel of {prf:ref}`def-fejer-kernel`. Put $H=N+1$ and $x=2\pi s$ for $s\in\mathbb{R}$.
Then $e(j(s+\mathbb{Z}))=e^{ijx}$ and $|j|<H$ means $|j|\le N$. Thus (1) gives

$$
K_H(s+\mathbb{Z})=K_N^{(2\pi)}(2\pi s).
$$

The two formulas in (2) follow from {prf:ref}`prop-fejer-kernel`(1), including the value $H$ at the identity.
:::

:::{prf:theorem} Fejér means of period one
:label: thm-fejer-theorem

Let $f\colon\mathbb{T}\to\mathbb{C}$ be continuous. For each integer $H\geq1$ let

$$
\sigma_Hf(t)=\sum_{|j|<H}\Bigl(1-\frac{|j|}H\Bigr)\widehat f(j)e(jt)\qquad(t\in\mathbb{T}),
$$

the arithmetic mean of the partial sums $\sum_{|j|\le n}\widehat f(j)e(jt)$ for $0\le n<H$. For normalised Haar measure $m$ we have

$$
\sigma_Hf(t)=\int_{\mathbb{T}}f(t-s)K_H(s)\,dm(s),\qquad
\|\sigma_Hf\|_\infty\le\|f\|_\infty.
$$

For every trigonometric polynomial $p(t)=\sum_{|j|\le n}a_je(jt)$ with $n<H$,

$$
\|\sigma_Hf-f\|_\infty\le 2\|f-p\|_\infty+\frac1H\sum_{|j|\le n}|j|\,|a_j|.
$$

In particular $\sigma_Hf\to f$ uniformly. If $f$ is real and $a\le f\le b$, then $a\le\sigma_Hf\le b$.
:::

:::{prf:proof}
Each frequency $j$ with $|j|<H$ occurs in $H-|j|$ of the $H$ partial sums. To compare their mean with
{prf:ref}`def-fejer-kernel`, put $g(x)=f(x/(2\pi)+\mathbb{Z})$. By {prf:ref}`ex-characters-of-tori`(2)
and {prf:ref}`def-fourier-series`, the change of variable $x=2\pi s$ takes $ds$ to $dx/(2\pi)$
and gives $\widehat g(j)=\widehat f(j)$.
Writing $\sigma_N^{(2\pi)}$ for the average of the partial sums through degree $N$, we have for $H=N+1$

$$
\sigma_Hf(s+\mathbb{Z})=(\sigma_N^{(2\pi)}g)(2\pi s).
$$

The convolution formula follows from {prf:ref}`prop-fejer-kernel`(3) and {prf:ref}`ex-fejer-kernel`.
Here $s\mapsto t-s$ preserves $m$ by {prf:ref}`prop-haar-measure-compact-abelian`(1), so the same integral equals
$\int_{\mathbb{T}}f(s)K_H(t-s)\,dm(s)$. The kernel is nonnegative with integral one, which gives the norm bound.
The order bounds and uniform convergence are precisely {prf:ref}`thm-fejer-uniform-summability`(1) in these coordinates.
Parts (2) and (3) of that theorem give convergence in $L^p$ for $1\le p<\infty$ and convergence to the midpoint
of the one-sided limits for $L^1$ functions wherever both limits exist.

For the polynomial estimate, {prf:ref}`lem-orthogonality-of-characters-compact`(3) gives

$$
\sigma_Hp(t)-p(t)=-\frac1H\sum_{|j|\le n}|j|a_je(jt).
$$

Apply the norm bound to $f-p$ and the triangle inequality to
$\sigma_H(f-p)+(\sigma_Hp-p)+(p-f)$. This also proves uniform convergence directly.
Choose $p$ by {prf:ref}`thm-trigonometric-polynomials-dense`(1) so that $2\|f-p\|_\infty$ is as small as desired,
then let $H$ tend to infinity with $p$ fixed.
:::

(sec-height-independence-riesz-products)=
## Independence of bounded height and Riesz products

A Riesz product is a product of nonnegative trigonometric polynomials, each of which depends on one character. It is useful when these
characters satisfy no relation with small exponents, because then its Fourier coefficients can be read off from the factors.

:::{prf:definition} Independence of height $H$
:label: def-height-independent-set

Let $\Gamma$ be an abelian group, let $S\subseteq\Gamma$, and let $H\geq1$ be an integer. The set $S$ is *$H$-independent* if the following
holds: if $(b_s)_{s\in S}$ is a family of integers with $|b_s|\le H$ for all $s$, with $b_s=0$ for all but finitely many $s$, and with
$\sum_{s\in S}b_ss=0$, then $b_s=0$ for all $s\in S$. A $1$-independent set is also called *quasi-independent*. If $\Gamma$ is a group of
characters $\widehat G$, then the relation $\sum_sb_ss=0$ is written $\prod_{\chi\in S}\chi^{b_\chi}=1$.
:::

:::{prf:proposition} Properties of $H$-independent sets
:label: prop-height-independent-sets

Let $\Gamma$ be an abelian group, let $S\subseteq\Gamma$, and let $H\geq1$ be an integer.

1. The set $S$ is $1$-independent if and only if it is dissociated.
1. If $S$ is $H$-independent, then every subset of $S$ is $H$-independent, $S$ is $H'$-independent for $1\le H'\le H$, and the order of
   every element of $S$ is infinite or greater than $H$. In particular $0\notin S$.
1. Let $B$ be the set of the families $(b_s)_{s\in S}$ of integers with $b_s=0$ for all but finitely many $s$. The set $S$ is
   $H$-independent if and only if the sums $\sum_sb_ss$ are distinct for distinct $b\in B$ with $0\le b_s\le H$ for all $s$. It is
   $2H$-independent if and only if these sums are distinct for distinct $b\in B$ with $|b_s|\le H$ for all $s$.
1. Let $\varphi\colon\Gamma\to\Gamma'$ be a homomorphism of abelian groups that is injective on the subgroup generated by $S$. Then $S$ is
   $H$-independent if and only if $\varphi(S)$ is $H$-independent.
1. Let $a\geq2$ be an integer. The set $\{a^j:j\geq0\}\subseteq\mathbb{Z}$ is $H$-independent if and only if $a>H$.
:::

:::{prf:proof}
(1) A relation as in the definition with $H=1$ that is not trivial is a relation $\sum_{s\in F}\varepsilon_ss=0$ with a nonempty finite set
$F\subseteq S$ and $\varepsilon_s\in\{-1,1\}$. By {prf:ref}`prop-dissociated-set`(3) such a relation exists if and only if $S$ is not
dissociated.

(2) The first two claims are clear. If $s\in S$ has a finite order $n\le H$, then $ns=0$ is a nontrivial relation, so that $S$ is not
$H$-independent. The element $0$ has the order $1$.

(3) The difference $c=b-b'$ of two distinct families with values in $\{0,\dots,H\}$ is a nonzero family with $|c_s|\le H$. Every family
$c\in B$ with $|c_s|\le H$ is such a difference, namely with $b_s=\max(c_s,0)$ and $b'_s=\max(-c_s,0)$. The sums for $b$ and $b'$ are equal
if and only if $\sum_sc_ss=0$. This proves the first equivalence. In the same way the differences of two families with values in
$\{-H,\dots,H\}$ are the families $c\in B$ with $|c_s|\le2H$: for such a family $c$ let $b_s=\lceil c_s/2\rceil$ and $b'_s=-\lfloor
c_s/2\rfloor$. Both have absolute value at most $H$, and $b_s-b'_s=c_s$.

(4) The map $\varphi$ is injective on $S$, and for $b\in B$ we have $\sum_sb_s\varphi(s)=\varphi(\sum_sb_ss)$, which is $0$ if and only if
$\sum_sb_ss=0$.

(5) If $a\le H$, then $a\cdot1+(-1)\cdot a=0$ is a nontrivial relation between the distinct elements $1$ and $a$. Let $a>H$, and let
$\sum_{j=0}^Jb_ja^j=0$ with $|b_j|\le H$ and $b_J\neq0$. Then

$$
a^J\le|b_Ja^J|=\Bigl|\sum_{j<J}b_ja^j\Bigr|\le H\sum_{j<J}a^j=H\,\frac{a^J-1}{a-1}\le a^J-1,
$$

a contradiction.
:::

:::{prf:remark} Other names
:label: rem-degrees-of-independence

A set $S\subseteq\Gamma$ is called *$H$-degree independent* if every relation $\sum_sb_ss=0$ as in {prf:ref}`def-height-independent-set`
implies $b_ss=0$ for all $s\in S$, which is a weaker conclusion than $b_s=0$. The two conclusions are the same if the order of every element
of $S$ is infinite or greater than $H$. By {prf:ref}`prop-height-independent-sets`(2) the elements of an $H$-independent set have this
property. So a set is $H$-independent if and only if it is $H$-degree independent and the order of each of its elements is infinite or
greater than $H$.

The $1$-degree independent sets are also called quasi-independent, and the $2$-degree independent sets *dissociate*. The first of these
notions differs from {prf:ref}`def-height-independent-set` only in that $0$ may belong to the set. A $2$-degree independent set that does
not contain $0$ is dissociated in the sense of {prf:ref}`def-dissociated-set`, but the converse is false: the subset $\{1,2\}$ of
$\mathbb{Z}$ is dissociated, and $2\cdot1-1\cdot2=0$ although $2\cdot1\neq0$.
:::

:::{prf:proposition} Riesz products
:label: prop-riesz-product

Let $G$ be a compact Hausdorff abelian group with normalised Haar measure $m$, let $F\subseteq\widehat G$ be a finite set, and let $D\geq0$
be an integer. For every $\chi\in F$ let $p_\chi(t)=\sum_{|j|\le D}c_{\chi,j}e(jt)$ be a trigonometric polynomial on $\mathbb{T}$, let
$c_{\chi,j}=0$ for $|j|>D$, and let

$$
P(x)=\prod_{\chi\in F}\ \sum_{|j|\le D}c_{\chi,j}\,\chi(x)^j\qquad(x\in G) .
$$

1. The function $P$ is a trigonometric polynomial on $G$, and for every $\psi\in\widehat G$

   $$
     \widehat P(\psi)=\sum_b\ \prod_{\chi\in F}c_{\chi,b_\chi},
   $$

   where $b=(b_\chi)_{\chi\in F}$ runs through the families of integers with $|b_\chi|\le D$ for all $\chi\in F$ and $\prod_{\chi\in
   F}\chi^{b_\chi}=\psi$. In particular $\int_GP\,dm$ is the sum over the families with $\prod_{\chi\in F}\chi^{b_\chi}=1$.
1. If $c_{\chi,0}=1$ for all $\chi\in F$, and if $D=0$ or $F$ is $D$-independent, then $\int_GP\,dm=1$. If moreover $p_\chi(t)$ is real and
   nonnegative for all $\chi\in F$ and $t\in\mathbb{T}$, then $P\geq0$, and $Pm$ is a regular Borel probability measure on $G$.
1. If $c_{\chi,0}=1$ for all $\chi\in F$, and if $F$ is $(D+1)$-independent, then

   $$
     \widehat P(\chi)=c_{\chi,1}\qquad\text{and}\qquad\widehat P(\overline\chi)=c_{\chi,-1}\qquad(\chi\in F) .
   $$
1. Let $F$ be quasi-independent, and let $a_\chi$ be complex numbers with $|a_\chi|\le1$ for $\chi\in F$. The function $R=\prod_{\chi\in
   F}(1+\operatorname{Re}(a_\chi\chi))$ is nonnegative, and $\int_GR\,dm=1$. If $F$ is $2$-independent, then $\widehat
   R(\chi)=\frac12a_\chi$ for $\chi\in F$.
1. Let $H\geq1$, let $F$ be $H$-independent, let $w_\chi\in\mathbb{S}$ for $\chi\in F$, and let

   $$
     R(x)=\prod_{\chi\in F}\frac1H\Bigl|\sum_{j=0}^{H-1}w_\chi^j\chi(x)^j\Bigr|^2\qquad(x\in G) .
   $$

   Then $R\geq0$, $\int_GR\,dm=1$, and $\int_GR\,\overline\chi\,dm=(1-\frac1H)w_\chi$ and $\int_GR\,\chi\,dm=(1-\frac1H)\overline{w_\chi}$
   for $\chi\in F$.
:::

:::{prf:proof}
(1) We multiply out. Since $\overline\chi=\chi^{-1}$,

$$
P=\sum_b\Bigl(\prod_{\chi\in F}c_{\chi,b_\chi}\Bigr)\prod_{\chi\in F}\chi^{b_\chi},
$$

where $b$ runs through all families of integers with $|b_\chi|\le D$. We collect the terms with the same character $\prod_\chi\chi^{b_\chi}$
and use {prf:ref}`lem-orthogonality-of-characters-compact`(3). The integral of $P$ is $\widehat P(1)$.

(2) If $\prod_\chi\chi^{b_\chi}=1$ and $|b_\chi|\le D$, then $b=0$. This is trivial for $D=0$, and for $D\geq1$ it is the assumption. So by
(1) $\int P\,dm=\prod_\chi c_{\chi,0}=1$. Let $x\in G$, and let $t_\chi\in\mathbb{T}$ be the element with $e(t_\chi)=\chi(x)$. Then
$P(x)=\prod_\chi p_\chi(t_\chi)$, which is nonnegative if all $p_\chi$ are. The measure $Pm$ is regular by
{prf:ref}`prop-fourier-coefficients-properties`(2).

(3) Let $\chi_0\in F$ and $\sigma\in\{-1,1\}$. Let $b$ be a family with $|b_\chi|\le D$ and $\prod_\chi\chi^{b_\chi}=\chi_0^\sigma$. We
subtract $\sigma$ from $b_{\chi_0}$ and leave the other numbers as they are. The resulting family $b'$ satisfies
$\prod_\chi\chi^{b'_\chi}=1$ and $|b'_\chi|\le D+1$. So $b'=0$, that is, $b_{\chi_0}=\sigma$ and $b_\chi=0$ for $\chi\neq\chi_0$. If
$D\geq1$, this family is admitted, and (1) gives $\widehat
P(\chi_0^\sigma)=c_{\chi_0,\sigma}\prod_{\chi\neq\chi_0}c_{\chi,0}=c_{\chi_0,\sigma}$. If $D=0$, there is no family $b$ of the required
kind, and $\widehat P(\chi_0^\sigma)=0=c_{\chi_0,\sigma}$.

(4) This is the case $D=1$ with $p_\chi(t)=1+\operatorname{Re}(a_\chi e(t))=1+\frac12a_\chi e(t)+\frac12\overline{a_\chi}e(-t)\geq0$. The
first claims are (2), and the last one is (3).

(5) Let $w_\chi=e(u_\chi)$ with $u_\chi\in\mathbb{T}$. The function $R$ is the product $P$ for $D=H-1$ and

$$
p_\chi(t)=K_H(t+u_\chi)=\sum_{|j|<H}\Bigl(1-\frac{|j|}H\Bigr)w_\chi^j\,e(jt)\geq0
$$

with the Fejér kernel $K_H$ ({prf:ref}`ex-fejer-kernel`(1)), so that $c_{\chi,0}=1$, $c_{\chi,1}=(1-\frac1H)w_\chi$, and
$c_{\chi,-1}=(1-\frac1H)\overline{w_\chi}$. These formulas also hold for $H=1$. For $H\geq2$ the set $F$ is $(H-1)$-independent. So the
first two claims follow from (2) and the others from (3), since $\int R\,\overline\chi\,dm=\widehat R(\chi)$ and $\int R\,\chi\,dm=\widehat
R(\overline\chi)$.
:::

In item (4) the assumption that $F$ is $2$-independent cannot be replaced by quasi-independence. For example, the subset $F=\{1,2\}$ of
$\mathbb{Z}=\widehat{\mathbb{T}}$ is quasi-independent, since $\pm1$, $\pm2$, and $\pm1\pm2$ are not $0$. For $R(t)=(1+\cos2\pi
t)(1+\cos4\pi t)$ the coefficient at the character $e(t)$ is $\frac12+\frac14$, because $1=2-1$.

:::{prf:example} Riesz products along the powers of an integer
:label: ex-riesz-products-powers

Let $a\geq3$ and $J\geq1$ be integers, let $s_j\in[0,1]$ and $u_j\in\mathbb{T}$ for $0\le j<J$, and let

$$
R(t)=\prod_{j=0}^{J-1}\bigl(1+s_j\operatorname{Re}e(a^jt+u_j)\bigr)\qquad(t\in\mathbb{T}) .
$$

Then $R\geq0$ and $\int_{\mathbb{T}}R\,dm=1$, where $m$ is the normalised Haar measure of $\mathbb{T}$. If
$n=\sum_{j=0}^{J-1}\varepsilon_ja^j$ with $\varepsilon_j\in\{-1,0,1\}$, then the numbers $\varepsilon_j$ are determined by $n$, and

$$
\widehat R(n)=\prod_{j:\varepsilon_j\neq0}\frac{s_j}2\,e(\varepsilon_ju_j) .
$$

For all other integers $n$ we have $\widehat R(n)=0$. In particular $\widehat R(a^j)=\frac{s_j}2e(u_j)$ for $0\le j<J$.
:::

:::{prf:proof}
The set $\{a^j:0\le j<J\}$ is $2$-independent by {prf:ref}`prop-height-independent-sets`(5) and (2). So the sums $\sum_j\varepsilon_ja^j$
with $\varepsilon_j\in\{-1,0,1\}$ are distinct ({prf:ref}`prop-height-independent-sets`(3) with $H=1$). The function $R$ is the product in
{prf:ref}`prop-riesz-product`(4) with the coefficients $s_je(u_j)$. So $R\geq0$ and $\int R\,dm=1$, and the formula for $\widehat R(n)$ is
{prf:ref}`prop-riesz-product`(1), in which the sum has at most one term.
:::

(sec-dense-multiples-kronecker)=
## Dense multiples and Kronecker's theorem

:::{prf:proposition} Elements with dense multiples
:label: prop-dense-multiples-compact-abelian

Let $G$ be a compact Hausdorff abelian group with normalised Haar measure $m$, and let $g\in G$. The following statements are equivalent.

1. $\chi(g)\neq1$ for every character $\chi\in\widehat G$ with $\chi\neq1$.
1. For every continuous function $f\colon G\to\mathbb{C}$ the averages $\frac1N\sum_{n=1}^Nf(x+ng)$ converge to $\int_Gf\,dm$ for
   $N\to\infty$, uniformly in $x\in G$.
1. For every nonempty open set $W\subseteq G$ there are infinitely many integers $n\geq1$ with $ng\in W$.
1. The set $\{ng:n\in\mathbb{Z}\}$ is dense in $G$.
:::

:::{prf:proof}
(1) $\Rightarrow$ (2). For $f\in C(G,\mathbb{C})$, $N\geq1$, and $x\in G$ let $M_Nf(x)=\frac1N\sum_{n=1}^Nf(x+ng)$. For the character $1$ we
have $M_N1=1=\int1\,dm$. For a character $\chi\neq1$ the geometric series gives

$$
|M_N\chi(x)|=\Bigl|\frac{\chi(x)}N\sum_{n=1}^N\chi(g)^n\Bigr|=\frac1N\Bigl|\frac{\chi(g)^N-1}{\chi(g)-1}\Bigr|\le\frac2{N|\chi(g)-1|} .
$$

This converges to $0=\int\chi\,dm$ ({prf:ref}`lem-orthogonality-of-characters-compact`(1)), uniformly in $x$. So the claim holds for
trigonometric polynomials. Let $f\in C(G,\mathbb{C})$ and $\varepsilon>0$. By {prf:ref}`thm-trigonometric-polynomials-dense`(1) there is a
trigonometric polynomial $p$ with $\|f-p\|_\infty<\varepsilon$. Then $|M_Nf(x)-M_Np(x)|<\varepsilon$ and $|\int f\,dm-\int
p\,dm|<\varepsilon$, and so $|M_Nf(x)-\int f\,dm|<3\varepsilon$ for all $x\in G$ if $N$ is large.

(2) $\Rightarrow$ (3). Let $u\in W$. Then $W-u$ is a neighbourhood of $0$. Let $k$ be the function of
{prf:ref}`lem-positive-definite-bumps`(2) for this neighbourhood, and let $f(x)=k(x-u)$. Then $0\le f\le1$, $f(x)=0$ for $x\in G\setminus
W$, and $\int f\,dm=\int k\,dm=\widehat k(1)>0$ by the invariance of $m$ ({prf:ref}`prop-haar-measure-compact-abelian`(1)). If $ng\in W$ for
only $r$ integers $n\geq1$, then $M_Nf(0)\le\frac rN$ for all $N$, and this converges to $0$, in contradiction to (2).

(3) $\Rightarrow$ (4). This is clear.

(4) $\Rightarrow$ (1). If $\chi(g)=1$, then $\chi(ng)=1$ for all $n\in\mathbb{Z}$. Since $\chi$ is continuous, $\chi=1$.
:::

A topological group with an element whose integral multiples are dense is called *monothetic*. The implication from (4) to (3) holds for the
elements of every compact group, by {prf:ref}`prop-powers-compact-groups`(1).

:::{prf:proposition} Kronecker's approximation theorem
:label: prop-kronecker-approximation-tuples

Let $d\geq1$ be an integer, and let $\theta=(\theta_1,\dots,\theta_d)\in\mathbb{T}^d$. The following statements are equivalent.

1. If $b_1,\dots,b_d$ are integers with $b_1\theta_1+\dots+b_d\theta_d=0$ in $\mathbb{T}$, then $b_1=\dots=b_d=0$.
1. The set $\{n\theta:n\geq1\}$ is dense in $\mathbb{T}^d$.
1. For all $u_1,\dots,u_d\in\mathbb{T}$, every $\varepsilon>0$, and every integer $n_0$ there is an integer $n\geq n_0$ with
   $\|n\theta_i-u_i\|<\varepsilon$ for $i=1,\dots,d$.
1. For every continuous function $f\colon\mathbb{T}^d\to\mathbb{C}$ the averages $\frac1N\sum_{n=1}^Nf(x+n\theta)$ converge to
   $\int_{\mathbb{T}^d}f\,dm$ for $N\to\infty$, uniformly in $x\in\mathbb{T}^d$, where $m$ is the normalised Haar measure of $\mathbb{T}^d$.

If $\theta_i$ is the class of the real number $\alpha_i$ for $i=1,\dots,d$, then (1) holds if and only if the real numbers
$1,\alpha_1,\dots,\alpha_d$ are linearly independent over $\mathbb{Q}$.
:::

:::{prf:proof}
We apply {prf:ref}`prop-dense-multiples-compact-abelian` to $G=\mathbb{T}^d$ and $g=\theta$. By {prf:ref}`ex-characters-of-tori`(1) the
characters of $\mathbb{T}^d$ are the functions $\chi_b(x)=e(b_1x_1+\dots+b_dx_d)$ with $b\in\mathbb{Z}^d$, and $\chi_b=1$ only for $b=0$.
Since $e$ is injective, $\chi_b(\theta)=1$ if and only if $b_1\theta_1+\dots+b_d\theta_d=0$. So (1) is item (1) of that proposition for
$\theta$, and (4) is its item (2). The sets $\{x\in\mathbb{T}^d:\|x_i-u_i\|<\varepsilon\text{ for }i=1,\dots,d\}$ form a basis of the
topology of $\mathbb{T}^d$ ({prf:ref}`prop-circle-metric`(1)). So (3) says that every nonempty open set contains $n\theta$ for infinitely
many integers $n\geq1$, which is item (3) of that proposition. Finally (3) implies (2), and (2) implies item (4) of that proposition. So all
these statements are equivalent.

For the last claim, $b_1\theta_1+\dots+b_d\theta_d=0$ holds if and only if there is an integer $b_0$ with
$b_0+b_1\alpha_1+\dots+b_d\alpha_d=0$. If $1,\alpha_1,\dots,\alpha_d$ are linearly independent over $\mathbb{Q}$, then (1) follows. Suppose
that they are linearly dependent. Multiplying a nontrivial relation with rational coefficients by a common denominator, we obtain integers
$b_0,\dots,b_d$ that are not all $0$ and satisfy $b_0+b_1\alpha_1+\dots+b_d\alpha_d=0$. If $b_1=\dots=b_d=0$, then $b_0=0$ as well. So one
of the numbers $b_1,\dots,b_d$ is not $0$, and (1) fails.
:::

% history

Fejér considered integrable real functions that become infinite at only finitely many points.
At a point of continuity or a jump he obtained the mean of the two one-sided limits (p. 59 of {cite}`Fejer1904`).
For continuous periodic functions he proved uniform convergence. His integral formula gives the order bounds (p. 60 of {cite}`Fejer1904`).
With $n=H$ and $s=\beta/\pi$, the kernel measure in his integral becomes $K_H(s)\,ds$ with the kernel of
{prf:ref}`ex-fejer-kernel`. The sign of the shift is immaterial since the kernel is even.

The multiples of a point of a torus are dense if its coordinates satisfy no integral relation. Weyl described this in 1916 as a famous
approximation theorem of Kronecker {cite:p}`Kronecker1884`, which dates from 1884, and sharpened it: the multiples are uniformly distributed
(Satz 4, p. 319 of {cite}`Weyl1916`). He deduced uniform distribution from the behaviour of the averages of the functions $e(b\cdot x)$,
which for the multiples of a point are geometric series, and used that every continuous periodic function can be approximated uniformly by
trigonometric polynomials (pp. 315–316 and 319 of {cite}`Weyl1916`). The proof of {prf:ref}`prop-dense-multiples-compact-abelian` is this
argument for compact abelian groups.

F. Riesz answered in 1918 the question whether the Fourier coefficients of a continuous function of bounded variation, multiplied by their
indices, must converge to $0$. His counterexample is the limit of the integrals of the products $(1+\cos
x)(1+\cos4x)\cdots(1+\cos4^{k-1}x)$, corrected by a linear function. He used that these products are nonnegative, that they have the mean
value one, and that each of them is a section of the next one (pp. 313–314 of {cite}`Riesz1918`). He remarked that other factors
$1+\alpha_j\cos4^jx$ and other sequences that grow fast enough can be used as well (p. 315 of {cite}`Riesz1918`). Such products carry his
name.

In 1927 Peter and Weyl proved for compact Lie groups that the coefficients of the irreducible representations form a complete orthogonal
system, and that these representations determine the elements of the group {cite:p}`PeterWeyl1927`. The theorem that the characters of a
compact abelian group separate its points is known as the abelian case of the Peter–Weyl theorem (Corollary 11.5.1, p. 177 of
{cite}`AussenhoferDikranjanGiordanoBruno2022`). With the Stone–Weierstrass theorem it gives the density of the trigonometric polynomials
(Corollary 12.1.10, p. 191 of {cite}`AussenhoferDikranjanGiordanoBruno2022`). In lecture notes of 2009 Tao states that the characters are an
orthonormal basis, and he obtains this for tori and for finite cyclic groups from the density (Theorem 21 and the discussion after it of
{cite}`Tao2009Fourier`).

Wiener proved in his paper of 1932 on Tauberian theorems {cite:p}`Wiener1932` that the reciprocal of a periodic function with an absolutely
convergent Fourier series is again such a function if the function vanishes nowhere, as Eymard reports in his paper of 1964 (p. 223 of
{cite}`Eymard1964`). Eymard called it classical that the integrable functions on a locally compact abelian group $\Gamma$ correspond to a
Banach algebra $A(G)$ of functions on the dual group $G$, and he defined such an algebra for every locally compact group (pp. 181 and 209 of
{cite}`Eymard1964`). In his lemma on functions that are $1$ on a given compact set and $0$ off a given open set, these functions are
normalised correlations of two indicator functions ((3.2), p. 208 of {cite}`Eymard1964`).

The polynomials of {prf:ref}`lem-rudin-shapiro-polynomials` were introduced independently by Shapiro in his thesis of 1951
{cite:p}`Shapiro1951` and by Rudin in 1959 {cite:p}`Rudin1959`, and Golay had considered their sequence of coefficients (Section 3 of
{cite}`BalisterBollobasMorrisSahasrabudheTiba2020`). They are explicit polynomials with coefficients $\pm1$ whose supremum norm is bounded
by a constant times the square root of the number of the coefficients.

Bourgain used Riesz products along quasi-independent sets of characters in 1985 (p. 138 of {cite}`Bourgain1985`). Hare and Yang multiplied
nonnegative trigonometric polynomials whose first Fourier coefficients are close to one along $n$-degree independent sets (Definition 2 and
Section 3 of the arXiv version of {cite}`HareYang2019`). Lupini's preprint of 2026, which has not been refereed, defines $H$-independent
sets as on this page and uses the products of shifted Fejér kernels of {prf:ref}`prop-riesz-product`(5) (Sections 3.2 and 3.3 of
{cite}`LupiniSidon2026`). The same preprint uses the numbers $\Delta(P,Q)$, normalised autocorrelations, tent functions, and Rudin–Shapiro
polynomials for its results on Bohr closures (Section 4 of {cite}`LupiniSidon2026`). The first item of
{prf:ref}`lem-positive-definite-bumps` is a detail of a proof there (Lemma 4.2 of {cite}`LupiniSidon2026`).

% formalisation-note

In Mathlib, `Mathlib/Analysis/Fourier/AddCircle.lean` and `Mathlib/Analysis/Fourier/AddCircleMulti.lean` treat the circle and finite powers
of the circle: the density of the trigonometric polynomials, the orthonormal basis, Parseval's identity, and the uniform convergence of a
Fourier series with summable coefficients. For compact groups with a family of characters that separates the points, Tau Ceti has the
density of the trigonometric polynomials, the uniqueness for continuous functions, and the inversion formula for summable coefficients in
`TauCeti/Analysis/Fourier/CompactAbelian.lean`. It also has the uniqueness of the transform of finite positive measures
(`TauCeti/Analysis/Fourier/Pontryagin/Uniqueness.lean`) and the Riemann–Lebesgue lemma for the circle
(`TauCeti/Analysis/Fourier/RiemannLebesgue.lean`). The Fejér kernel is in `TauCeti/Analysis/Fourier/Fejer.lean`. Its order is $H$ here, or $N+1$ when the last partial sum has degree $N$.
The linked declarations concern the kernel. They do not prove the approximation estimate or convergence of the means.
Kronecker's theorem is
in `TauCeti/NumberTheory/DiophantineApproximation/Kronecker.lean`. The code has no Banach algebra $A(G)$, no Rudin–Shapiro polynomials, no
independence of height $H$ for $H\geq2$, and no Riesz products.
