(sec-helson-sets)=
# Helson sets

A Helson set is a compact subset of a compact abelian group on which every continuous function agrees with the sum of an absolutely
convergent Fourier series. For example, in the compact group of all sequences of zeros and ones, with the addition modulo $2$, the sequences
with at most one entry $1$ form an infinite Helson set. The whole group is not a Helson set, and neither is any other infinite compact
abelian group.

This page contains, as its main results, the dual criterion, by which a compact set is a Helson set if and only if the total variation of
the measures that it carries is bounded by a constant times the supremum of their Fourier–Stieltjes transforms
({prf:ref}`prop-helson-set-dual-criterion`); the theorem that a Helson set in an infinite group carries no measure other than $0$ whose
transform vanishes at infinity ({prf:ref}`thm-helson-sets-vanishing-transforms`), so that its Haar measure is $0$
({prf:ref}`prop-helson-sets-haar-null`); and the theorem that a compact set that is not a Helson set carries arbitrarily many probability
measures on pairwise disjoint compact subsets whose transforms are uniformly as close to each other as desired
({prf:ref}`thm-helson-many-measures`).

It also contains the definition of Helson sets and of the Helson constant ({prf:ref}`def-helson-set`); operations on measures and their
effect on the transforms ({prf:ref}`lem-operations-on-close-transforms`); the behaviour of the Helson constant under inclusion, translation,
and homomorphisms ({prf:ref}`prop-helson-sets-elementary`); finite sets and the example above ({prf:ref}`ex-helson-sets`); a lemma that
finds, for one of two mutually singular probability measures with close transforms, a density of moderate size with a uniformly small
transform ({prf:ref}`lem-splitting-close-transforms`); and a lemma that transfers densities from one probability measure to another one with
a close transform ({prf:ref}`lem-transfer-close-transforms`).

**Conventions.** Compact groups are Hausdorff, and abelian groups are written additively, with the neutral element $0$. The notation is that
of {prf:ref}`def-fourier-stieltjes-transform` and {prf:ref}`def-absolutely-convergent-fourier-series`. In particular
$\mathbb{S}=\{z\in\mathbb{C}:|z|=1\}$, the group $\widehat G$ consists of the continuous homomorphisms $\chi\colon G\to\mathbb{S}$, the
Fourier–Stieltjes transform of $\mu$ is $\widehat\mu(\chi)=\int_G\overline\chi\,d\mu$, the number $\|\mu\|$ is the total variation
$|\mu|(G)$, and $\|\cdot\|_A$ is the norm of the algebra $A(G)$. Since $\chi\mapsto\overline\chi$ is a bijection of $\widehat G$, we have
$\sup_\chi|\widehat\mu(\chi)|=\sup_\chi|\int_G\chi\,d\mu|$. A *regular Borel probability measure* on $G$ is a measure $P\geq0$ on the Borel
sets of $G$ that is regular and has $P(G)=1$. We write $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ and $e(t)=e^{2\pi ix}$ for
$t=x+\mathbb{Z}\in\mathbb{T}$. The function $\mathbf{1}_A$ is the indicator function of $A$, and $x_+=\max(x,0)$ for $x\in\mathbb{R}$.
Functions have complex values unless something else is said. For a compact space $K$, the space $C(K)$ consists of the continuous functions
$f\colon K\to\mathbb{C}$, with the norm $\|f\|_K=\sup_{x\in K}|f(x)|$, which is $0$ if $K$ is empty.

(sec-helson-sets-and-measures)=
## Helson sets and measures

:::{prf:definition} Helson set, Helson constant
:label: def-helson-set

Let $G$ be a compact Hausdorff abelian group, and let $K\subseteq G$ be a compact set, which may be empty.

1. The set $K$ is a *Helson set* if every continuous function $f\colon K\to\mathbb{C}$ is the restriction to $K$ of a function that belongs
   to $A(G)$.
1. The *Helson constant* $\alpha(K)\in[0,\infty]$ is the infimum of the real numbers $c\geq0$ with the following property: every $f\in C(K)$
   is the restriction to $K$ of a function $g\in A(G)$ with $\|g\|_A\le c\,\|f\|_K$. If there is no such number $c$, then
   $\alpha(K)=\infty$.
1. A regular complex Borel measure $\mu$ on $G$ is *carried* by a Borel set $B\subseteq G$ if $|\mu|(G\setminus B)=0$.
:::

{prf:ref}`prop-helson-set-dual-criterion`(1) shows that $K$ is a Helson set if and only if $\alpha(K)$ is finite. Examples with the constant
$1$ are the nonempty Kronecker sets; see also {prf:ref}`prop-kronecker-sets-elementary`(2).

:::{prf:lemma} Densities, normalisation, and disjoint supports
:label: lem-operations-on-close-transforms

Let $G$ be a compact Hausdorff abelian group, and let $K\subseteq G$ be a compact set.

1. Let $\sigma$ be a regular Borel measure on $G$ with $\sigma(G)<\infty$, and let $u\colon G\to\mathbb{C}$ be a Borel function with
   $\int|u|\,d\sigma<\infty$. The measure $u\sigma$ with the density $u$ is a regular complex Borel measure on $G$, its variation is
   $|u|\sigma$, and $\int_Gf\,d(u\sigma)=\int_Gfu\,d\sigma$ for every bounded Borel function $f\colon G\to\mathbb{C}$.
1. If $\nu$ is a regular complex Borel measure on the compact space $K$, then $\mu(A)=\nu(A\cap K)$ defines a regular complex Borel measure
   $\mu$ on $G$ that is carried by $K$, and $\|\mu\|=\|\nu\|$ and $\int_Gf\,d\mu=\int_Kf\,d\nu$ for every $f\in C(G)$. Every regular complex
   Borel measure $\mu$ on $G$ that is carried by $K$ arises in this way from exactly one $\nu$, namely from the restriction of $\mu$ to the
   Borel subsets of $K$.
1. Let $\mu_1\geq0$ and $\mu_2\geq0$ be finite regular Borel measures on $G$ with $a_1=\mu_1(G)>0$ and $a_2=\mu_2(G)>0$. Then

   $$
     \Delta\bigl(a_1^{-1}\mu_1,\,a_2^{-1}\mu_2\bigr)\le\frac{2\,\Delta(\mu_1,\mu_2)}{a_1} .
   $$
1. Let $r\geq1$, let $P_1,\dots,P_r$ be pairwise mutually singular regular Borel probability measures on $G$ that are carried by $K$, and
   let $\eta>0$. There are pairwise disjoint compact sets $K_1,\dots,K_r\subseteq K$ and regular Borel probability measures
   $P_1',\dots,P_r'$ on $G$ such that $P_i'$ is carried by $K_i$, $P_i'\ll P_i$, and $\|P_i-P_i'\|\le\eta$ for every $i$, and
   $\Delta(P_i',P_j')\le\Delta(P_i,P_j)+2\eta$ for all $i$ and $j$.
:::

:::{prf:proof}
(1) The variation is $|u|\sigma$ by {prf:ref}`prop-complex-densities`(2), and it is finite. Let $A\subseteq G$ be a Borel set, and let
$\varepsilon>0$. There is $\delta>0$ such that $\int_C|u|\,d\sigma<\varepsilon$ for every Borel set $C$ with $\sigma(C)<\delta$
({prf:ref}`prop-integral-absolute-continuity`(2)), and there is a compact set $C'\subseteq A$ with $\sigma(A\setminus C')<\delta$
({prf:ref}`prop-regular-measures`(2)). So $(|u|\sigma)(A\setminus C')<\varepsilon$. Hence the finite measure $|u|\sigma$ is inner regular,
and it is regular by {prf:ref}`prop-regular-measures`(3). The formula for the integral holds for indicator functions by the definition of
$u\sigma$, for simple functions by linearity, and for bounded Borel functions because they are uniform limits of simple functions and both
sides are at most $\|f\|_\infty\int|u|\,d\sigma$ in absolute value, where $\|f\|_\infty=\sup|f|$
({prf:ref}`cor-integrals-for-complex-measures`(3)).

(2) The definition of the variation gives $|\mu|(A)=|\nu|(A\cap K)$ for every Borel set $A\subseteq G$, since a partition of $A$ induces one
of $A\cap K$, and $\mu$ vanishes on the Borel subsets of $G\setminus K$. So $\mu$ is carried by $K$ and $\|\mu\|=\|\nu\|$. For a Borel set
$A\subseteq G$ and $\varepsilon>0$ there is a compact set $C\subseteq A\cap K$ with $|\nu|((A\cap K)\setminus C)<\varepsilon$, by
{prf:ref}`prop-regular-measures`(2) on $K$. So $|\mu|$ is inner regular, and it is regular by {prf:ref}`prop-regular-measures`(3). The
formula for the integrals holds for the indicator functions of Borel sets, and hence for simple functions and their uniform limits.
Conversely, let $\mu$ be carried by $K$, and let $\nu$ be its restriction to the Borel subsets of $K$. By the same two parts of
{prf:ref}`prop-regular-measures`, first on $G$ and then on $K$, the measure $|\nu|$ is regular. The numbers $\mu(A\setminus K)$ are $0$,
because $|\mu(A\setminus K)|\le|\mu|(G\setminus K)=0$ ({prf:ref}`prop-variation-of-complex-measures`(1)), and so $\mu(A)=\nu(A\cap K)$. The
measure $\nu$ is determined by $\mu$, since $\nu(A)=\mu(A)$ for the Borel sets $A\subseteq K$.

(3) We have

$$
\frac{\mu_1}{a_1}-\frac{\mu_2}{a_2}=\frac{\mu_1-\mu_2}{a_1}+\frac{a_2-a_1}{a_1}\cdot\frac{\mu_2}{a_2} .
$$

The integral of a character with respect to the probability measure $\mu_2/a_2$ has absolute value at most $1$, and
$|a_1-a_2|=|\int1\,d\mu_1-\int1\,d\mu_2|\le\Delta(\mu_1,\mu_2)$. So the integral of every character with respect to the left side has
absolute value at most $2\Delta(\mu_1,\mu_2)/a_1$.

(4) We may assume that $\eta\le1$. For $i<j$ choose a Borel set $A_{ij}\subseteq G$ with $P_i(G\setminus A_{ij})=0$ and $P_j(A_{ij})=0$. Let

$$
A_i=K\cap\bigcap_{j>i}A_{ij}\cap\bigcap_{j<i}(G\setminus A_{ji})\qquad(1\le i\le r) .
$$

Then $P_i(A_i)=1$. If $i<j$, then $A_i\subseteq A_{ij}$ and $A_j\subseteq G\setminus A_{ij}$. So these sets are pairwise disjoint. By
{prf:ref}`prop-regular-measures`(2) there is a compact set $K_i\subseteq A_i$ with $P_i(K_i)\geq1-\eta/2>0$. Let $P_i'(A)=P_i(A\cap
K_i)/P_i(K_i)$ for Borel sets $A\subseteq G$. This is the probability measure with the density $\mathbf{1}_{K_i}/P_i(K_i)$ with respect to
$P_i$. It is regular by (1), it is carried by $K_i$, and $P_i'\ll P_i$. Moreover, by (1),

$$
\|P_i-P_i'\|=\int_G\Bigl|1-\frac{\mathbf{1}_{K_i}}{P_i(K_i)}\Bigr|\,dP_i=P_i(G\setminus K_i)+(1-P_i(K_i))=2(1-P_i(K_i))\le\eta .
$$

Since $\Delta(P_i,P_i')\le\|P_i-P_i'\|$ ({prf:ref}`prop-fourier-coefficients-properties`(1)), the last assertion follows from the triangle
inequality for $\Delta$.
:::

:::{prf:proposition} Dual criterion for Helson sets
:label: prop-helson-set-dual-criterion

Let $G$ be a compact Hausdorff abelian group, and let $K\subseteq G$ be a compact set.

1. The set $K$ is a Helson set if and only if $\alpha(K)<\infty$.
1. Let $\Lambda$ be the set of the real numbers $L\geq0$ such that the inequality

   $$
     \|\mu\|\le L\sup_{\chi\in\widehat G}|\widehat\mu(\chi)|
   $$

   holds for every regular complex Borel measure $\mu$ on $G$ that is carried by $K$. The set $K$ is a Helson set if and only if $\Lambda$
   is not empty. If $K$ is a Helson set, then $\alpha(K)$ is the least element of $\Lambda$.
1. Let $0<\delta<\frac12$, and let $\mu\neq0$ be a regular complex Borel measure on $G$ with $|\widehat\mu(\chi)|\le\delta\|\mu\|$ for every
   $\chi\in\widehat G$. There are mutually singular regular Borel probability measures $P$ and $Q$ on $G$ with $P\ll|\mu|$, $Q\ll|\mu|$, and
   $\Delta(P,Q)\le8\delta$.
1. If $K$ is a Helson set, and $P$ and $Q$ are mutually singular regular Borel probability measures on $G$ that are carried by $K$, then
   $\alpha(K)\,\Delta(P,Q)\geq2$.
1. The set $K$ is not a Helson set if and only if for every $\varepsilon>0$ there are mutually singular regular Borel probability measures
   $P$ and $Q$ on $G$ that are carried by $K$ and satisfy $\Delta(P,Q)<\varepsilon$.
:::

:::{prf:proof}
The restriction map $\rho\colon A(G)\to C(K)$ is linear, and $\|\rho(g)\|_K\le\|g\|_A$
({prf:ref}`prop-absolutely-convergent-fourier-series`(2)). Both spaces are Banach spaces
({prf:ref}`prop-absolutely-convergent-fourier-series`(2) and {prf:ref}`ex-continuous-function-spaces`). For a regular complex Borel measure
$\mu$ on $G$ we write $s(\mu)=\sup_{\chi\in\widehat G}|\widehat\mu(\chi)|=\sup_{\chi\in\widehat G}|\int\chi\,d\mu|$.

(1) If $\alpha(K)<\infty$, then $\rho$ is surjective. Conversely, let $\rho$ be surjective. By the open mapping theorem
({prf:ref}`thm-open-mapping`) there is $r>0$ such that every $f\in C(K)$ with $\|f\|_K<r$ is $\rho(g)$ for some $g$ with $\|g\|_A<1$. If
$f\in C(K)$ and $f\neq0$, then $\frac{r}{2\|f\|_K}f=\rho(g)$ with $\|g\|_A<1$, and so $f$ is the restriction of a function of norm less than
$\frac2r\|f\|_K$. The function $0$ is the restriction of $0$. Hence $\alpha(K)\le\frac2r$.

(2) Suppose first that $K$ is a Helson set, and let $c$ be a number as in {prf:ref}`def-helson-set`(2), which exists by (1). Let $\mu$ be a
regular complex Borel measure on $G$ that is carried by $K$, and let $\nu$ be the measure on $K$ of
{prf:ref}`lem-operations-on-close-transforms`(2). For $f\in C(K)$ with $\|f\|_K\le1$ choose $g\in A(G)$ with $\rho(g)=f$ and $\|g\|_A\le c$.
By {prf:ref}`prop-absolutely-convergent-fourier-series`(6),

$$
\Bigl|\int_Kf\,d\nu\Bigr|=\Bigl|\int_Gg\,d\mu\Bigr|\le\|g\|_A\,s(\mu)\le c\,s(\mu) .
$$

By the Riesz representation theorem ({prf:ref}`thm-riesz-representation`) the supremum of the left side over all such $f$ is
$\|\nu\|=\|\mu\|$. So $\|\mu\|\le c\,s(\mu)$. Since $\alpha(K)$ is the infimum of the numbers $c$, and $s(\mu)<\infty$, we get
$\|\mu\|\le\alpha(K)s(\mu)$. So $\alpha(K)\in\Lambda$.

Let now $L\in\Lambda$. We show that $\alpha(K)\le L$. With (1) this proves (2). Every number larger than $L$ also belongs to $\Lambda$, and
so we may assume that $L>0$. Let $D\subseteq C(K)$ be the closure of $\{\rho(g):g\in A(G),\ \|g\|_A\le1\}$. It is a closed convex set. We
claim that every $f_0\in C(K)$ with $\|f_0\|_K\le1/L$ belongs to $D$. Otherwise {prf:ref}`thm-separation`(2), applied to $D$ and to the
compact set $\{f_0\}$, gives a continuous linear functional $\varphi$ on $C(K)$ and a real number $\beta$ with
$\operatorname{Re}\varphi\le\beta$ on $D$ and $\operatorname{Re}\varphi(f_0)>\beta$. By {prf:ref}`thm-riesz-representation` there is a
regular complex Borel measure $\nu$ on $K$ with $\varphi(f)=\int_Kf\,d\nu$. Let $\mu$ be the measure on $G$ that corresponds to $\nu$ by
{prf:ref}`lem-operations-on-close-transforms`(2). If $\chi\in\widehat G$ and $z\in\mathbb{S}$, then $\|z\chi\|_A=1$ and so
$\operatorname{Re}(z\int_G\chi\,d\mu)=\operatorname{Re}\varphi(\rho(z\chi))\le\beta$. Hence $s(\mu)\le\beta$, and

$$
\beta<\operatorname{Re}\varphi(f_0)\le\|f_0\|_K\,\|\nu\|\le\frac{\|\mu\|}{L}\le s(\mu)\le\beta ,
$$

which is a contradiction.

Let $0<\varepsilon<1$, and let $f\in C(K)$ with $\|f\|_K\le1$. We define $f_n\in C(K)$ with $\|f_n\|_K\le\varepsilon^n$ for $n\geq0$. Let
$f_0=f$. If $f_n$ is defined, then $\frac1{L\varepsilon^n}f_n$ has norm at most $1/L$, and by the claim there is $g_n\in A(G)$ with
$\|g_n\|_A\le1$ and $\|\frac1{L\varepsilon^n}f_n-\rho(g_n)\|_K\le\varepsilon/L$. Let $f_{n+1}=f_n-L\varepsilon^n\rho(g_n)$. Then
$\|f_{n+1}\|_K\le\varepsilon^{n+1}$. The series $g=\sum_{n\geq0}L\varepsilon^ng_n$ converges in the Banach space $A(G)$, its norm is at most
$L/(1-\varepsilon)$, and $\rho(g)=\sum_{n\geq0}(f_n-f_{n+1})=f$, because $f_n\to0$. By scaling, every $f\in C(K)$ is the restriction of a
function of norm at most $\frac{L}{1-\varepsilon}\|f\|_K$. So $\alpha(K)\le L/(1-\varepsilon)$ for every such $\varepsilon$, and
$\alpha(K)\le L$.

(3) We may assume that $\|\mu\|=1$. Let $\overline\mu(A)=\overline{\mu(A)}$. Then $\int\chi\,d\overline\mu$ is the complex conjugate of
$\int\overline\chi\,d\mu$, and so $s(\overline\mu)=s(\mu)\le\delta$. The real part $\mu_1=\frac12(\mu+\overline\mu)$ and the imaginary part
$\mu_2=\frac1{2i}(\mu-\overline\mu)$ satisfy $s(\mu_1)\le\delta$ and $s(\mu_2)\le\delta$. By
{prf:ref}`prop-variation-of-complex-measures`(3) we have $1=\|\mu\|\le\|\mu_1\|+\|\mu_2\|$ and $|\mu_l|\le|\mu|$ for $l=1,2$. Let $\nu$ be
one of $\mu_1$ and $\mu_2$ with $\|\nu\|\geq\frac12$, and let $\lambda=\nu/\|\nu\|$. This is a signed measure with $\|\lambda\|=1$ and
$s(\lambda)\le2\delta$. Let $\lambda=\lambda^+-\lambda^-$ be its Jordan decomposition ({prf:ref}`thm-jordan-decomposition-signed-measure`),
and let $p=\lambda^+(G)$ and $q=\lambda^-(G)$. Then $p+q=\|\lambda\|=1$ by {prf:ref}`prop-variation-of-complex-measures`(2), and
$|p-q|=|\int1\,d\lambda|\le2\delta<1$. So $p$ and $q$ are positive. Exchanging $\lambda$ and $-\lambda$ if necessary, we may assume that
$p\geq\frac12$. The measures $\lambda^+$ and $\lambda^-$ are mutually singular, and they are at most $|\lambda|\le|\mu|/\|\nu\|$. So for a
Borel set $A$ and a compact set $C\subseteq A$ the numbers $\lambda^\pm(A\setminus C)$ are at most $|\mu|(A\setminus C)/\|\nu\|$, and
$\lambda^+$ and $\lambda^-$ are regular by {prf:ref}`prop-regular-measures`(2) and (3). Let $P=\lambda^+/p$ and $Q=\lambda^-/q$. These
probability measures are mutually singular and absolutely continuous with respect to $|\mu|$. Since
$\Delta(\lambda^+,\lambda^-)=s(\lambda)\le2\delta$, {prf:ref}`lem-operations-on-close-transforms`(3) gives
$\Delta(P,Q)\le4\delta/p\le8\delta$.

(4) The measure $P-Q$ is carried by $K$. By {prf:ref}`prop-variation-of-complex-measures`(5) its variation is $P+Q$, and so $\|P-Q\|=2$. Now
(2) gives $2\le\alpha(K)s(P-Q)=\alpha(K)\Delta(P,Q)$.

(5) If $K$ is a Helson set, then $\Delta(P,Q)\geq2/\alpha(K)$ for all measures as in (5), by (4), where $\alpha(K)>0$ if there are such
measures. So the condition fails for $\varepsilon=2/\alpha(K)$, or for every $\varepsilon$ if there are no such measures. Conversely, let
$K$ not be a Helson set, and let $\varepsilon>0$. Choose $\delta$ with $0<\delta<\frac12$ and $8\delta<\varepsilon$. By (2), the number
$1/\delta$ does not belong to $\Lambda$. So there is a regular complex Borel measure $\mu$ carried by $K$ with $\|\mu\|>s(\mu)/\delta$. Then
$\mu\neq0$ and $s(\mu)\le\delta\|\mu\|$. The measures $P$ and $Q$ of (3) are carried by $K$, because they are absolutely continuous with
respect to $|\mu|$.
:::

The inequality in {prf:ref}`prop-helson-set-dual-criterion`(2) is the counterpart, for measures on a compact group, of the inequality that
defines Sidon sets of characters. For a Sidon set, the sum of the absolute values of the coefficients of a trigonometric polynomial with
characters from the set is at most a constant times the supremum of the polynomial (compare {prf:ref}`def-sidon-set-harmonic-analysis`).

:::{prf:proposition} Subsets, translates, and homomorphisms
:label: prop-helson-sets-elementary

Let $G$ be a compact Hausdorff abelian group, and let $K\subseteq G$ be a compact set.

1. If $K\neq\emptyset$, then $\alpha(K)\geq1$. Moreover $\alpha(\emptyset)=0$.
1. If $K'\subseteq K$ is a compact set, then $\alpha(K')\le\alpha(K)$.
1. $\alpha(K+a)=\alpha(K)$ for every $a\in G$, and $\alpha(-K)=\alpha(K)$.
1. Let $G'$ be a compact Hausdorff abelian group, and let $\varphi\colon G\to G'$ be a continuous homomorphism whose restriction to $K$ is
   injective. Then $\alpha(K)\le\alpha(\varphi(K))$, where $\alpha(\varphi(K))$ is the Helson constant of $\varphi(K)$ as a subset of $G'$.

In particular, compact subsets, translates, and reflections of Helson sets are Helson sets, and in (4) the set $K$ is a Helson set if
$\varphi(K)$ is one.
:::

:::{prf:proof}
The sets $K+a$, $-K$, and $\varphi(K)$ are compact, because they are images of $K$ under continuous maps ({prf:ref}`prop-compact-sets`(3)).

(1) If $K\neq\emptyset$ and $g\in A(G)$ is $1$ on $K$, then $\|g\|_A\geq\|g\|_\infty\geq1$
({prf:ref}`prop-absolutely-convergent-fourier-series`(2)). So every number $c$ as in {prf:ref}`def-helson-set`(2) is at least $1$. For
$K=\emptyset$ the only element of $C(K)$ is the restriction of the function $0$, and $c=0$ has the property.

(2) If $\alpha(K)=\infty$, there is nothing to prove. Otherwise a measure that is carried by $K'$ is carried by $K$, and so $\alpha(K)$
belongs to the set $\Lambda$ of {prf:ref}`prop-helson-set-dual-criterion`(2) for $K'$. Hence $\alpha(K')\le\alpha(K)$.

(3) Let $f\in C(K+a)$, and let $c$ be as in {prf:ref}`def-helson-set`(2) for $K$. The function $x\mapsto f(x+a)$ on $K$ is the restriction
of some $g\in A(G)$ with $\|g\|_A\le c\|f\|_{K+a}$. The function $x\mapsto g(x-a)$ has the same norm
({prf:ref}`prop-absolutely-convergent-fourier-series`(3)) and extends $f$. So $\alpha(K+a)\le\alpha(K)$. Since $K=(K+a)-a$, equality holds.
The same argument with $x\mapsto g(-x)$ proves the assertion on $-K$.

(4) The restriction $\varphi_K\colon K\to\varphi(K)$ is a continuous bijection of a compact space onto a compact Hausdorff space, and so it
is a homeomorphism ({prf:ref}`thm-compact-to-hausdorff`). Let $c$ be a number as in {prf:ref}`def-helson-set`(2) for $\varphi(K)$, and let
$f\in C(K)$. The function $f\circ\varphi_K^{-1}$ is the restriction of some $h\in A(G')$ with $\|h\|_A\le c\|f\|_K$. By
{prf:ref}`prop-absolutely-convergent-fourier-series`(4) the function $h\circ\varphi$ belongs to $A(G)$ and has norm at most $c\|f\|_K$. It
extends $f$. So $\alpha(K)\le c$.
:::

:::{prf:example} Finite sets, and an infinite Helson set
:label: ex-helson-sets

1. Let $G$ be a compact Hausdorff abelian group, and let $K=\{x_1,\dots,x_n\}\subseteq G$ have $n\geq1$ elements. Then
   $1\le\alpha(K)\le\sqrt n$, and so $K$ is a Helson set.

   For the proof let $\mu$ be a regular complex Borel measure on $G$ that is carried by $K$, let $c_j=\mu(\{x_j\})$, and let
   $s=\sup_\chi|\widehat\mu(\chi)|$. By {prf:ref}`lem-positive-definite-bumps`(2) there is $k\in A(G)$ with $k(0)=1$, $k(x_l-x_j)=0$ for
   $l\neq j$, nonnegative Fourier coefficients, and $\|k\|_A=1$. Let $f(x)=\sum_j\overline{c_j}\,k(x-x_j)$. Then $\int
   f\,d\mu=\sum_j|c_j|^2$ and

   $$
     \widehat f(\chi)=\widehat k(\chi)\sum_{j=1}^n\overline{c_j\chi(x_j)}=\widehat k(\chi)\,\overline{\int_G\chi\,d\mu} ,
   $$

   so that $\|f\|_A\le s$. By {prf:ref}`prop-absolutely-convergent-fourier-series`(6) we get $\sum_j|c_j|^2\le s^2$, and the Cauchy–Schwarz
   inequality ({prf:ref}`prop-cauchy-schwarz`) gives $\|\mu\|=\sum_j|c_j|\le\sqrt n\,s$. The bounds of $\alpha(K)$ follow from
   {prf:ref}`prop-helson-set-dual-criterion`(2) and {prf:ref}`prop-helson-sets-elementary`(1).
1. The bound $\sqrt n$ is attained for $K=G=\mathbb{Z}/n\mathbb{Z}$ if $n$ is odd. Let $f(j)=e^{2\pi ij^2/n}$ for $j\in G$. The characters
   are the functions $j\mapsto e^{2\pi ijl/n}$ with $l\in G$. The square of the absolute value of $\sum_je^{2\pi i(j^2-jl)/n}$ is

   $$
     \sum_{j,j'\in G}e^{2\pi i(j-j')(j+j'-l)/n}=\sum_{d\in G}e^{2\pi id(d-l)/n}\sum_{j'\in G}e^{2\pi i\cdot2dj'/n}=n ,
   $$

   where $d=j-j'$, because $2d\neq0$ in $G$ for $d\neq0$. So each of the $n$ Fourier coefficients of $f$ has the absolute value $1/\sqrt n$,
   and $\|f\|_A=\sqrt n$, while $|f|=1$. The only extension of $f$ to $G$ is $f$. Hence $\alpha(G)=\sqrt n$.
1. Let $G$ be the product of the groups $\mathbb{Z}/2\mathbb{Z}$ over the indices $n=1,2,\dots$, let $u_n\in G$ be the element whose $n$th
   coordinate is $1$ and whose other coordinates are $0$, and let $K=\{0\}\cup\{u_n:n\geq1\}$. Then $K$ is an infinite Helson set, and
   $\alpha(K)\le2$.

   For the proof note first that $K$ is compact, because $u_n\to0$. Let $\mu$ be a regular complex Borel measure carried by $K$, let
   $s=\sup_\chi|\widehat\mu(\chi)|$, and let $a_0$ and $a_n$ be the real parts of $\mu(\{0\})$ and $\mu(\{u_n\})$. For a finite set $F$ of
   positive integers the function $w_F(x)=(-1)^{\sum_{n\in F}x_n}$ is a character of $G$ with $w_F(0)=1$, $w_F(u_n)=-1$ for $n\in F$, and
   $w_F(u_n)=1$ for $n\notin F$. Let $\kappa=1$ if $a_0\geq0$, and $\kappa=-1$ otherwise. For $N\geq1$ let $F$ be the set of the $n\le N$
   with $\kappa a_n<0$. The real part of $\kappa\int w_F\,d\mu$ is

   $$
     |a_0|+\sum_{n=1}^N|a_n|+\kappa\sum_{n>N}a_n\le s .
   $$

   Since $\sum_n|a_n|\le\|\mu\|<\infty$, the limit $N\to\infty$ gives $|a_0|+\sum_n|a_n|\le s$. The same holds for the imaginary parts, and
   so $\|\mu\|=|\mu(\{0\})|+\sum_n|\mu(\{u_n\})|\le2s$. Now $\alpha(K)\le2$ follows from {prf:ref}`prop-helson-set-dual-criterion`(2).
:::

(sec-helson-sets-transforms-vanishing)=
## Measures whose transforms vanish at infinity

On a Helson set the transform of a measure cannot be much smaller than the measure. The next theorem uses this for sums of the form
$(\zeta_1\chi_1+\dots+\zeta_n\chi_n)\mu$. If $\widehat\mu$ vanishes at infinity, the characters can be chosen so far apart that the
transforms of the summands hardly overlap, while the total variation grows without bound.

:::{prf:theorem} Helson sets and transforms that vanish at infinity
:label: thm-helson-sets-vanishing-transforms

Let $G$ be an infinite compact Hausdorff abelian group, let $K\subseteq G$ be a Helson set, and let $\mu$ be a regular complex Borel measure
on $G$ that is carried by $K$. Suppose that the set $\{\chi\in\widehat G:|\widehat\mu(\chi)|\geq\varepsilon\}$ is finite for every
$\varepsilon>0$. Then $\mu=0$.
:::

:::{prf:proof}
The group $\widehat G$ is infinite. Indeed, suppose that it has finitely many elements, say $n$. Then $\chi^n=1$ for every $\chi\in\widehat
G$, so that every $\chi$ has its values in the set of the $n$ complex numbers $z$ with $z^n=1$. Since the characters separate the points of
$G$ ({prf:ref}`thm-characters-separate-points`), the group $G$ has at most $n^n$ elements, which is not the case.

*An inequality.* Let $z\in\mathbb{C}$ and $w\in\mathbb{S}$. Then

$$
\frac14\sum_{l=0}^3|z+i^lw|\geq|z|+\frac1{4+8|z|} .
$$ (eq-helson-four-rotations)

Let $\rho=|z|$, and write $\overline zw=\rho(\cos\theta+i\sin\theta)$ with a real number $\theta$. Then $|z\pm
w|^2=\rho^2+1\pm2\rho\cos\theta$ and $|z\pm iw|^2=\rho^2+1\mp2\rho\sin\theta$. One of the numbers $\cos^2\theta$ and $\sin^2\theta$ is at
most $\frac12$. If it is $\cos^2\theta$, then

$$
\begin{aligned}
(|z+w|+|z-w|)^2&=2(\rho^2+1)+2\sqrt{(\rho^2+1)^2-4\rho^2\cos^2\theta}\\
&\geq2(\rho^2+1)+2\sqrt{\rho^4+1}\geq4\bigl(\rho^2+\tfrac12\bigr) ,
\end{aligned}
$$

and $|z+iw|+|z-iw|\geq2\rho$. If it is $\sin^2\theta$, the same holds with the two pairs exchanged. So the left side of
{eq}`eq-helson-four-rotations` is at least

$$
\frac12\Bigl(\rho+\sqrt{\rho^2+\tfrac12}\Bigr)=\rho+\frac1{4\bigl(\sqrt{\rho^2+\frac12}+\rho\bigr)}\geq\rho+\frac1{4(1+2\rho)} ,
$$

because $\sqrt{\rho^2+\frac12}\le\rho+1$. This proves {eq}`eq-helson-four-rotations`.

*The construction.* Suppose that $\mu\neq0$. Let $\sigma=|\mu|$, $s=\|\mu\|>0$, and $L=\alpha(K)$, which is finite. There is a Borel
function $h\colon G\to\mathbb{S}$ with $\mu=h\sigma$ ({prf:ref}`thm-decomposition-of-complex-measures`(3)). If $f$ is a trigonometric
polynomial, let $f\mu$ denote the measure $fh\sigma$. By {prf:ref}`lem-operations-on-close-transforms`(1) it is a regular complex Borel
measure with the variation $|f|\sigma$, and it is carried by $K$. If $f=\sum_{j=1}^n\zeta_j\chi_j$, then
{prf:ref}`cor-integrals-for-complex-measures`(1) gives

$$
\widehat{f\mu}(\chi)=\sum_{j=1}^n\zeta_j\int_G\chi_j\overline\chi\,d\mu=\sum_{j=1}^n\zeta_j\,\widehat\mu(\overline{\chi_j}\chi)\qquad(\chi\in\widehat G) .
$$ (eq-helson-shifted-transforms)

We construct characters $\chi_1,\chi_2,\dots$ and numbers $\zeta_1,\zeta_2,\dots$ in $\{1,i,-1,-i\}$ such that the functions
$f_n=\sum_{j=1}^n\zeta_j\chi_j$, with $f_0=0$, and the numbers $N_n=\int_G|f_n|\,d\sigma$ satisfy, for $n\geq0$,

$$
\text{(a)}\quad N_{n+1}\geq N_n+\frac{s^2}{4s+8N_n},\qquad\qquad
\text{(b)}\quad\sup_{\chi\in\widehat G}|\widehat{f_n\mu}(\chi)|\le s+\sum_{j=1}^n2^{-j} .
$$

For $n=0$ the condition (b) holds. Suppose that $f_n$ is constructed and satisfies (b). The set
$F=\{\chi:|\widehat{f_n\mu}(\chi)|\geq2^{-n-1}\}$ is empty for $n=0$. For $n\geq1$ it is finite by {eq}`eq-helson-shifted-transforms` and
the hypothesis on $\widehat\mu$, since for $\chi\in F$ one of the $n$ numbers $|\widehat\mu(\overline{\chi_j}\chi)|$ is at least
$2^{-n-1}/n$. The set $E=\{\psi:|\widehat\mu(\psi)|\geq2^{-n-1}\}$ is finite too. Because $\widehat G$ is infinite, there is
$\chi_{n+1}\in\widehat G$ that is not of the form $\chi\overline\psi$ with $\chi\in F$ and $\psi\in E$. Let $\zeta\in\{1,i,-1,-i\}$, and let
$\chi\in\widehat G$. The transform of $(f_n+\zeta\chi_{n+1})\mu$ at $\chi$ is
$\widehat{f_n\mu}(\chi)+\zeta\widehat\mu(\overline{\chi_{n+1}}\chi)$. If $\chi\in F$, then $\overline{\chi_{n+1}}\chi\notin E$, and the
second summand is smaller than $2^{-n-1}$ in absolute value. If $\chi\notin F$, then the first summand is smaller than $2^{-n-1}$, and the
second one is at most $s$ ({prf:ref}`prop-fourier-coefficients-properties`(1)). So (b) holds for $n+1$ with every choice of $\zeta$.

By {eq}`eq-helson-four-rotations`, with $z=f_n(x)$ and $w=\chi_{n+1}(x)$, the average of the four integrals
$\int_G|f_n+i^l\chi_{n+1}|\,d\sigma$ with $0\le l\le3$ is at least $N_n+\int_G\frac{d\sigma}{4+8|f_n|}$. So there is $\zeta_{n+1}=i^l$ for
which $N_{n+1}\geq N_n+\int_G\frac{d\sigma}{4+8|f_n|}$. By the Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`),

$$
s^2=\Bigl(\int_G1\,d\sigma\Bigr)^2\le\int_G(4+8|f_n|)\,d\sigma\int_G\frac{d\sigma}{4+8|f_n|}=(4s+8N_n)\int_G\frac{d\sigma}{4+8|f_n|} .
$$

This proves (a) and completes the construction.

*The contradiction.* By (a) the sequence $(N_n)$ is increasing. It is unbounded, because $N_n\le N$ for all $n$ would give $N_{n+1}-N_n\geq
s^2/(4s+8N)>0$ for all $n$. But $N_n=\|f_n\mu\|$, and {prf:ref}`prop-helson-set-dual-criterion`(2) and (b) give $\|f_n\mu\|\le
L\sup_\chi|\widehat{f_n\mu}(\chi)|\le L(s+1)$ for every $n$. This is a contradiction, and so $\mu=0$.
:::

:::{prf:proposition} Helson sets have Haar measure zero
:label: prop-helson-sets-haar-null

Let $G$ be an infinite compact Hausdorff abelian group with normalised Haar measure $m$. If $K\subseteq G$ is a Helson set, then $m(K)=0$,
and no nonempty open subset of $G$ is contained in $K$. In particular $G$ is not a Helson set.
:::

:::{prf:proof}
The measure $\mu=\mathbf{1}_Km$ is a regular complex Borel measure on $G$ with $\|\mu\|=m(K)$ and $\widehat\mu=\widehat{\mathbf{1}_K}$
({prf:ref}`prop-fourier-coefficients-properties`(2)). It is carried by $K$. By the Riemann–Lebesgue lemma
({prf:ref}`cor-riemann-lebesgue-compact-abelian`) the set $\{\chi:|\widehat\mu(\chi)|\geq\varepsilon\}$ is finite for every $\varepsilon>0$.
So $\mu=0$ by {prf:ref}`thm-helson-sets-vanishing-transforms`, and $m(K)=0$. A nonempty open set has positive Haar measure
({prf:ref}`prop-haar-measure-properties`(1)), and it is therefore not contained in $K$. Finally $m(G)=1$.
:::

The hypothesis that $G$ is infinite is needed. In a finite group every subset is a Helson set, by {prf:ref}`ex-helson-sets`(1), and only the
empty set has Haar measure $0$.

(sec-splitting-close-transforms)=
## Splitting a measure into two parts

If two mutually singular probability measures $P$ and $Q$ have very close transforms, then there are two mutually singular measures of
comparable total mass that have densities with respect to $P$ alone and whose transforms are close. They are the measures $f_+P$ and
$(-f)_+P$ for the function $f$ of the following lemma. The function $f$ exists unless all Borel functions with values in $[-1,1]$ can be
approximated in mean square, up to a fixed error, by trigonometric polynomials whose norms in $A(G)$ have a common bound. The proof shows
that such approximations would produce a function in $A(G)$ of moderate norm whose integral is large for $P$ and small for $Q$.

:::{prf:lemma} Functions with a uniformly small transform
:label: lem-splitting-close-transforms

Let $G$ be a compact Hausdorff abelian group, let $B\geq1$ be a real number, and let $P$ and $Q$ be mutually singular regular Borel
probability measures on $G$ with

$$
\Delta(P,Q)\le\frac1{100B^2} .
$$

There is a Borel function $f\colon G\to\mathbb{R}$ with

$$
\int_G|f|^2\,dP\le1,\qquad\int_G|f|\,dP\geq\frac1{100},\qquad\sup_{\chi\in\widehat G}\Bigl|\int_Gf\chi\,dP\Bigr|\le\frac1B .
$$
:::

:::{prf:proof}
For a Borel function $g\colon G\to\mathbb{C}$ let $\|g\|_P=(\int|g|^2\,dP)^{1/2}$. Let $\mathcal{C}$ be the set of the trigonometric
polynomials $p$ on $G$ with real values and $\|p\|_A\le B$. It is convex and contains $0$. The main step is to prove the following claim.

*Claim. There is a Borel function $b\colon G\to[-1,1]$ with $\|b-p\|_P\geq\frac1{100}$ for every $p\in\mathcal{C}$.*

Suppose that the claim is false. Then

$$
\text{for every Borel function }b\colon G\to[-1,1]\text{ there is }p\in\mathcal{C}\text{ with }\|b-p\|_P<\tfrac1{100} .
$$ (eq-helson-splitting-assumption)

*The sets $X$ and $Y$.* There is a Borel set $N$ with $P(G\setminus N)=0$ and $Q(N)=0$. By {prf:ref}`prop-regular-measures`(2) there are
compact sets $X\subseteq N$ and $Y\subseteq G\setminus N$ with

$$
P(X)\geq\tfrac{99}{100}\qquad\text{and}\qquad Q(G\setminus Y)\le\frac1{100B^2} .
$$

They are disjoint. The set $Y-X=\{y-x:y\in Y,x\in X\}$ is compact, as the image of $Y\times X$ under a continuous map
({prf:ref}`prop-compact-sets`(3)), and it does not contain $0$. By {prf:ref}`lem-positive-definite-bumps`(2), for the neighbourhood
$G\setminus(Y-X)$ of $0$, there is $k\in A(G)$ with $0\le k\le1$, $k(0)=1$, $k=0$ on $Y-X$, $\widehat k(\chi)\geq0$ for all $\chi$, and
$\sum_\chi\widehat k(\chi)=1$. Let $O$ be an open neighbourhood of $0$ with $k\geq\frac{99}{100}$ on $O$. The set $X$ is compact and not
empty. So there are $s\geq1$ and $x_1,\dots,x_s\in X$ such that the sets $x_j+O$ cover $X$. The sets

$$
X_j=\bigl(X\cap(x_j+O)\bigr)\setminus\bigcup_{l<j}(x_l+O)\qquad(1\le j\le s)
$$

are pairwise disjoint Borel sets with the union $X$, and $k(x-x_j)\geq\frac{99}{100}$ for $x\in X_j$.

*Weights on $\mathbb{Z}^s$.* For $a\in\mathbb{Z}^s$ and $u\in\mathbb{T}^s$ let $a\cdot u=a_1u_1+\dots+a_su_s\in\mathbb{T}$. Let $T$ be the
set of the $a\in\{-1,0,1\}^s$ with $a_1+\dots+a_s=1$. For $a\in T$ let $|a|_0$ be the number of its nonzero coordinates, and let
$g(a)=4^{1-|a|_0}$. Let $\iota_1,\dots,\iota_s$ be the standard basis of $\mathbb{Z}^s$. They belong to $T$, and $g(\iota_j)=1$. If $a\in
T$, then $|a|_0$ is odd, because $|a|_0$ and $a_1+\dots+a_s$ have the same parity. If $|a|_0=1$, then $a$ is one of the $\iota_j$. So

$$
0<g(a)\le\tfrac1{16}\qquad\text{for }a\in T\setminus\{\iota_1,\dots,\iota_s\} .
$$ (eq-helson-weights)

Let $H(u)=\sum_{a\in T}g(a)e(a\cdot u)$ for $u\in\mathbb{T}^s$. We integrate over $\mathbb{T}$ and $\mathbb{T}^s$ with respect to the
normalised Haar measures. Then

$$
\int_{\mathbb{T}^s}|H(u)|\,du\le4 .
$$ (eq-helson-kernel-norm)

Indeed, for $\theta\in\mathbb{T}$ the function

$$
\begin{aligned}
\Pi_\theta(u)&=\prod_{j=1}^s\Bigl(1+\tfrac14e(u_j-\theta)+\tfrac14e(\theta-u_j)\Bigr)\\
&=\sum_{a\in\{-1,0,1\}^s}4^{-|a|_0}e(a\cdot u)\,e\bigl(-(a_1+\dots+a_s)\theta\bigr)
\end{aligned}
$$

is nonnegative, since $e(t)+e(-t)$ is real and at least $-2$, and its integral over $\mathbb{T}^s$ is $1$. Moreover
$H(u)=4\int_{\mathbb{T}}e(\theta)\Pi_\theta(u)\,d\theta$. So $\int|H|\le4\int_{\mathbb{T}}\int_{\mathbb{T}^s}\Pi_\theta(u)\,du\,d\theta=4$
by {prf:ref}`thm-tonelli`.

*Simultaneous approximation.* For $\omega\in\mathbb{T}^s$ let $b_\omega(x)=e(\omega_j)$ for $x\in X_j$, and $b_\omega(x)=0$ for $x\in
G\setminus X$. Divide $\mathbb{T}$ into $1000$ half-open arcs of length $\frac1{1000}$. The products of these arcs form a finite partition
of $\mathbb{T}^s$ into nonempty Borel sets $\Omega_1,\dots,\Omega_M$. If $\omega$ and $\omega'$ belong to the same $\Omega_l$, then
$|e(\omega_j)-e(\omega_j')|\le\frac{2\pi}{1000}\le\frac1{100}$ for every $j$. Choose $\omega^{(l)}\in\Omega_l$ for every $l$. We apply
{eq}`eq-helson-splitting-assumption` to the real and the imaginary part of $b_{\omega^{(l)}}$ and get trigonometric polynomials $\lambda_l$
with $\|\lambda_l\|_A\le2B$ and $\|\lambda_l-b_{\omega^{(l)}}\|_P\le\frac2{100}$. For $\omega\in\Omega_l$ let $\lambda_\omega=\lambda_l$.
Since $|b_\omega-b_{\omega^{(l)}}|\le\frac1{100}$, we have

$$
\|\lambda_\omega-b_\omega\|_P\le\tfrac3{100}\le\tfrac1{20}\qquad\text{and}\qquad\|\lambda_\omega\|_P\le\tfrac{21}{20}\qquad(\omega\in\mathbb{T}^s) .
$$ (eq-helson-splitting-approximation)

*Fourier coefficients in $\omega$.* For $a\in\mathbb{Z}^s$, $u\in\mathbb{T}^s$, and $x\in G$ let

$$
L_a(x)=\int_{\mathbb{T}^s}\lambda_\omega(x)e(-a\cdot\omega)\,d\omega,\qquad
C_u(x)=\int_{\mathbb{T}^s}\lambda_\omega(x)\overline{\lambda_{\omega+u}(x)}\,d\omega .
$$

For a fixed $x$ the function $\omega\mapsto\lambda_\omega(x)$ takes finitely many values, and the numbers $L_a(x)$ are its Fourier
coefficients ({prf:ref}`ex-characters-of-tori`). The Fourier coefficient of $\omega\mapsto\lambda_{\omega+u}(x)$ at $a$ is $e(a\cdot
u)L_a(x)$. So Parseval's identity ({prf:ref}`thm-parseval-compact-abelian-group`(2)) gives

$$
C_u(x)=\sum_{a\in\mathbb{Z}^s}|L_a(x)|^2e(-a\cdot u) ,
$$ (eq-helson-correlation)

where the family $(|L_a(x)|^2)_a$ is summable. On the other hand, let $w_{l,l'}(u)$ be the Haar measure of
$\{\omega\in\Omega_l:\omega+u\in\Omega_{l'}\}$. Then

$$
C_u=\sum_{l,l'=1}^Mw_{l,l'}(u)\,\lambda_l\overline{\lambda_{l'}},\qquad\sum_{l,l'=1}^Mw_{l,l'}(u)=1,\qquad\|\lambda_l\overline{\lambda_{l'}}\|_A\le4B^2 ,
$$ (eq-helson-correlation-finite)

by {prf:ref}`prop-absolutely-convergent-fourier-series`(2) and (3), and the functions $w_{l,l'}$ are Borel functions by
{prf:ref}`thm-tonelli`. Let $W=C_0=\sum_a|L_a|^2$. Then $W(x)=\int|\lambda_\omega(x)|^2\,d\omega\geq0$, $\|W\|_A\le4B^2$, and hence
$W\le4B^2$ on $G$. By {eq}`eq-helson-splitting-approximation` and {prf:ref}`prop-absolutely-convergent-fourier-series`(6),

$$
\int_GW\,dP=\int_{\mathbb{T}^s}\|\lambda_\omega\|_P^2\,d\omega\le\tfrac{441}{400},\qquad
\int_GW\,dQ\le\tfrac{441}{400}+\frac{4B^2}{100B^2}<\tfrac65 .
$$ (eq-helson-energy)

*The function $J$ and its norm.* For $a\in\mathbb{Z}^s$ let $\pi(a)=a_1x_1+\dots+a_sx_s\in G$, and let

$$
J(x)=\sum_{a\in T}g(a)\,k(x-\pi(a))\,|L_a(x)|^2\qquad(x\in G) .
$$

We show that $J\in A(G)$ and $\|J\|_A\le16B^2$. For $\chi\in\widehat G$ let $u_\chi\in\mathbb{T}^s$ be the point with
$e((u_\chi)_j)=\chi(x_j)$ for every $j$. Then $\chi(\pi(a))=e(a\cdot u_\chi)$. Since $k(x-\pi(a))=\sum_\chi\widehat
k(\chi)\chi(x)\overline{\chi(\pi(a))}$, we get

$$
J=\sum_{\chi\in\widehat G}\widehat k(\chi)\,\chi\,J_\chi\qquad\text{with}\qquad J_\chi(x)=\sum_{a\in T}g(a)e(-a\cdot u_\chi)|L_a(x)|^2 .
$$

By {eq}`eq-helson-correlation`, whose series converges uniformly in $u$, and by the orthogonality of the characters of $\mathbb{T}^s$,

$$
\begin{aligned}
\int_{\mathbb{T}^s}H(v)\,C_{v+u_\chi}(x)\,dv
&=\sum_{a\in T}\sum_{a'\in\mathbb{Z}^s}g(a)|L_{a'}(x)|^2e(-a'\cdot u_\chi)\int_{\mathbb{T}^s}e((a-a')\cdot v)\,dv\\
&=J_\chi(x) .
\end{aligned}
$$

By {eq}`eq-helson-correlation-finite` the left side is $\sum_{l,l'}\bigl(\int
H(v)w_{l,l'}(v+u_\chi)\,dv\bigr)\lambda_l\overline{\lambda_{l'}}$. So $J_\chi$ is a trigonometric polynomial with

$$
\|J_\chi\|_A\le4B^2\int_{\mathbb{T}^s}|H(v)|\sum_{l,l'}w_{l,l'}(v+u_\chi)\,dv=4B^2\int_{\mathbb{T}^s}|H(v)|\,dv\le16B^2 ,
$$

by {eq}`eq-helson-kernel-norm`. Since $\|\chi J_\chi\|_A=\|J_\chi\|_A$ and $\sum_\chi\widehat k(\chi)=1$, the series for $J$ converges in
$A(G)$, and $\|J\|_A\le16B^2$. Hence

$$
\Bigl|\int_GJ\,dP-\int_GJ\,dQ\Bigr|\le16B^2\,\Delta(P,Q)\le\tfrac{16}{100} .
$$ (eq-helson-splitting-small-difference)

*The integral over $P$.* All summands of $J$ are nonnegative. Let $x\in X_j$. The summand for $a=\iota_j$ shows that
$J(x)\geq\frac{99}{100}|L_{\iota_j}(x)|^2$. Since $\int b_\omega(x)e(-\omega_j)\,d\omega=1$, the Cauchy–Schwarz inequality
({prf:ref}`prop-cauchy-schwarz`) gives

$$
|L_{\iota_j}(x)|\geq1-D(x),\qquad D(x)=\Bigl(\int_{\mathbb{T}^s}|\lambda_\omega(x)-b_\omega(x)|^2\,d\omega\Bigr)^{1/2} .
$$

Let $F(x)=|L_{\iota_j}(x)|$ for $x\in X_j$, and $F=0$ off $X$. Then $\mathbf{1}_X\le F+D$ on $G$, and the triangle inequality for
$\|\cdot\|_P$, {prf:ref}`thm-tonelli`, and {eq}`eq-helson-splitting-approximation` give

$$
\sqrt{\tfrac{99}{100}}\le\|\mathbf{1}_X\|_P\le\|F\|_P+\|D\|_P\le\|F\|_P+\tfrac1{20} .
$$

So $\|F\|_P\geq\frac{99}{100}-\frac5{100}=\frac{94}{100}$, and $\int J\,dP\geq\frac{99}{100}\bigl(\frac{94}{100}\bigr)^2>\frac{87}{100}$.

*The integral over $Q$.* Let $y\in Y$. Then $y-x_j\in Y-X$, and so $k(y-\pi(\iota_j))=k(y-x_j)=0$ for every $j$. By {eq}`eq-helson-weights`
all other $a\in T$ have $g(a)\le\frac1{16}$. So $J(y)\le\frac1{16}W(y)$. At every point of $G$ we have $J\le W\le4B^2$, since $g\le1$ and
$k\le1$. With {eq}`eq-helson-energy` we get

$$
\int_GJ\,dQ\le\tfrac1{16}\int_YW\,dQ+4B^2\,Q(G\setminus Y)\le\tfrac1{16}\cdot\tfrac65+\tfrac4{100}<\tfrac{12}{100} .
$$

The two estimates give $\int J\,dP-\int J\,dQ>\frac{75}{100}$, which contradicts {eq}`eq-helson-splitting-small-difference`. This proves the
claim.

*The function $f$.* Let $b$ be as in the claim. In the real Hilbert space $L^2(P;\mathbb{R})$ ({prf:ref}`ex-hilbert-spaces`) let
$\overline{\mathcal{C}}$ be the closure of $\mathcal{C}$. It is a nonempty closed convex set, and the distance $d$ of $b$ from it is at
least $\frac1{100}$. By {prf:ref}`thm-closed-convex-projection`(1) and (2) there is $c\in\overline{\mathcal{C}}$ with $\|b-c\|_P=d$ and
$\int(b-c)(p-c)\,dP\le0$ for every $p\in\mathcal{C}$. Let $f$ be a Borel function with real values that represents $(b-c)/d$. Then
$\|f\|_P=1$, and for every $p\in\mathcal{C}$

$$
\begin{aligned}
\int_G|f|\,dP\geq\int_Gfb\,dP&=\int_Gf(b-c)\,dP+\int_Gfc\,dP\\
&\geq d+\int_Gfp\,dP\geq\frac1{100}+\int_Gfp\,dP .
\end{aligned}
$$

With $p=0$ we get $\int|f|\,dP\geq\frac1{100}$. Let $\chi\in\widehat G$ and $z\in\mathbb{S}$. The real part $p$ of $Bz\chi$ belongs to
$\mathcal{C}$ ({prf:ref}`prop-absolutely-convergent-fourier-series`(3)). So $B\operatorname{Re}\bigl(z\int f\chi\,dP\bigr)=\int
fp\,dP\le\int|f|\,dP\le\|f\|_P=1$ by the Cauchy–Schwarz inequality. The supremum over $z$ is $B|\int f\chi\,dP|\le1$.
:::

(sec-transfer-close-transforms)=
## Transfer to another measure

If the transforms of $P$ and $Q$ are close, then every measure with a nonnegative and square integrable density with respect to $P$ is
close, in the same sense, to a measure with such a density with respect to $Q$. The bound in the next lemma depends on the norm of the
density, but not on the group or on the measures.

:::{prf:lemma} Transfer of densities between measures with close transforms
:label: lem-transfer-close-transforms

For every real number $M>0$ there is a nondecreasing function $\eta_M\colon(0,\infty)\to(0,\infty)$ with $\lim_{t\to0}\eta_M(t)=0$ and the
following property. Let $G$ be a compact Hausdorff abelian group, let $t>0$, let $P$ and $Q$ be regular Borel probability measures on $G$
with $\Delta(P,Q)\le t$, and let $h\colon G\to[0,\infty)$ be a Borel function with $\int h^2\,dP\le M^2$. There is a Borel function $u\colon
G\to[0,\infty)$ with

$$
\int_Gu^2\,dQ\le M^2\qquad\text{and}\qquad\Delta(hP,uQ)\le\eta_M(t) .
$$

The function $\eta_M$ depends only on $M$.
:::

:::{prf:proof}
*The function $\eta_M$.* For a polynomial $R(x)=\sum_jr_jx^j$ with real coefficients let $\|R\|_1=\sum_j|r_j|$ and
$d(R)=\max_{|x|\le1}|R(x)-(x_+)^2|$. For $t>0$ let

$$
\kappa(t)=\inf_R\bigl(2d(R)+t\|R\|_1\bigr)\qquad\text{and}\qquad\eta_M(t)=M\sqrt{\kappa(t)}+t ,
$$

where $R$ runs over all these polynomials. Both functions are nondecreasing in $t$. Let $\varepsilon>0$. By the Weierstrass approximation
theorem ({prf:ref}`thm-weierstrass-approximation`(1)) there is $R$ with $2d(R)\le\varepsilon$, and so $\kappa(t)\le2\varepsilon$ if
$t\|R\|_1\le\varepsilon$. Hence $\kappa(t)\to0$ and $\eta_M(t)\to0$ as $t\to0$.

*Positive parts.* Let $G$, $P$, $Q$, and $t$ be as in the statement, and let $p$ be a trigonometric polynomial with real values and
$\|p\|_A\le1$. We write $\|v\|_P$ and $\|v\|_Q$ for the norms of a function $v$ in $L^2(P)$ and in $L^2(Q)$. Then

$$
\bigl|\,\|p_+\|_P-\|p_+\|_Q\bigr|\le\sqrt{\kappa(t)} .
$$ (eq-helson-positive-parts)

Indeed $|p|\le1$ on $G$. For a polynomial $R$ as above, the function $R(p)$ belongs to $A(G)$ and has norm at most
$\sum_j|r_j|\|p\|_A^j\le\|R\|_1$, and $|R(p)-p_+^2|\le d(R)$ on $G$. So {prf:ref}`prop-absolutely-convergent-fourier-series`(6) gives

$$
\Bigl|\int_Gp_+^2\,dP-\int_Gp_+^2\,dQ\Bigr|\le2d(R)+\Bigl|\int_GR(p)\,dP-\int_GR(p)\,dQ\Bigr|\le2d(R)+t\|R\|_1 .
$$

The infimum over $R$ is $\kappa(t)$. Now {eq}`eq-helson-positive-parts` follows from $|x-y|\le\sqrt{|x^2-y^2|}$ for $x,y\geq0$.

*Finitely many characters.* Let $h$ be as in the statement, and let $\eta=\eta_M(t)>M\sqrt{\kappa(t)}$. In the real Hilbert space
$L^2(Q;\mathbb{R})$ ({prf:ref}`ex-hilbert-spaces`) let $\mathcal{U}$ be the set of the $u$ with $\|u\|_Q\le M$ and $\int_Au\,dQ\geq0$ for
every Borel set $A\subseteq G$. These are the elements of norm at most $M$ that are nonnegative almost everywhere. The set $\mathcal{U}$ is
bounded, closed, and convex. For a finite set $S\subseteq\widehat G$ let

$$
\mathcal{U}_S=\Bigl\{u\in\mathcal{U}:\Bigl|\int_Gh\chi\,dP-\int_Gu\chi\,dQ\Bigr|\le\eta\text{ for every }\chi\in S\Bigr\} .
$$

We show that $\mathcal{U}_S$ is not empty. This is clear if $S=\emptyset$. Let $S\neq\emptyset$. Hilbert spaces are reflexive
({prf:ref}`ex-reflexive-spaces`), and so $\mathcal{U}$ is compact for the weak topology of {prf:ref}`def-weak-topology`
({prf:ref}`thm-kakutani`). The map $u\mapsto(\int h\chi\,dP-\int u\chi\,dQ)_{\chi\in S}$ is affine and continuous from $L^2(Q;\mathbb{R})$
with the weak topology to $\mathbb{C}^S$. So the image $V$ of $\mathcal{U}$ is compact ({prf:ref}`prop-compact-sets`(3)) and convex, and it
is not empty. If $\mathcal{U}_S$ is empty, then $V$ is disjoint from the closed convex set $\{z\in\mathbb{C}^S:|z_\chi|\le\eta\text{ for
every }\chi\in S\}$. By {prf:ref}`thm-separation`(2) there are complex numbers $(c_\chi)_{\chi\in S}$ and a real number $\beta$ with
$\operatorname{Re}\sum_\chi c_\chi z_\chi\le\beta$ for the points $z$ of that set, and $\operatorname{Re}\sum_\chi c_\chi z_\chi>\beta$ for
$z\in V$. The supremum of the left side over the first set is $\eta\sum_\chi|c_\chi|$. So

$$
\eta\sum_{\chi\in S}|c_\chi|<\operatorname{Re}\sum_{\chi\in S}c_\chi\Bigl(\int_Gh\chi\,dP-\int_Gu\chi\,dQ\Bigr)\qquad\text{for every }u\in\mathcal{U} .
$$

Since the inequality is strict, the numbers $c_\chi$ are not all $0$, and we may scale them so that $\sum_\chi|c_\chi|=1$. Let $p$ be the
real part of $\sum_\chi c_\chi\chi$. This trigonometric polynomial has real values and $\|p\|_A\le1$
({prf:ref}`prop-absolutely-convergent-fourier-series`(3)), and the inequality says that $\eta<\int hp\,dP-\int up\,dQ$ for every
$u\in\mathcal{U}$. If $\|p_+\|_Q>0$, choose $u=Mp_+/\|p_+\|_Q$, and otherwise $u=0$. In both cases $u\in\mathcal{U}$ and $\int
up\,dQ=M\|p_+\|_Q$. Since $h\geq0$, the Cauchy–Schwarz inequality ({prf:ref}`prop-cauchy-schwarz`) gives $\int hp\,dP\le\int hp_+\,dP\le
M\|p_+\|_P$. So

$$
\eta<M\bigl(\|p_+\|_P-\|p_+\|_Q\bigr)\le M\sqrt{\kappa(t)}
$$

by {eq}`eq-helson-positive-parts`. This contradicts the choice of $\eta$.

*All characters.* By the same continuity, the sets $\mathcal{U}_S$ are closed subsets of $\mathcal{U}$ for the weak topology, for which
$\mathcal{U}$ is compact. They are not empty, and $\mathcal{U}_{S\cup S'}\subseteq\mathcal{U}_S\cap\mathcal{U}_{S'}$. So they have a common
element $u$ ({prf:ref}`prop-compact-intersections`(1)). We represent $u$ by a Borel function with values in $[0,\infty)$. The functions $h$
and $u$ are integrable for $P$ and $Q$, by the Cauchy–Schwarz inequality. So, by {prf:ref}`lem-operations-on-close-transforms`(1), the
measures $hP$ and $uQ$ are regular, and $\Delta(hP,uQ)=\sup_\chi|\int h\chi\,dP-\int u\chi\,dQ|\le\eta$.
:::

(sec-many-measures-close-transforms)=
## Many measures with close transforms

By {prf:ref}`prop-helson-set-dual-criterion`(5), a compact set that is not a Helson set carries pairs of mutually singular probability
measures with close transforms. The next theorem replaces pairs by any number of measures. The number $\delta(r,\varepsilon)$ in it does not
depend on the group or on the set. So, if a class of compact sets has a common $r$ and $\varepsilon$ for which such measures do not exist,
then the Helson constants of these sets are bounded by the common constant $1/\delta(r,\varepsilon)$. [](#sec-bohr-separation-sidon-sets)
treats the closures of Sidon sets of integers in the Bohr compactification of $\mathbb{Z}$, which are such a class if the Sidon constants
are bounded.

:::{prf:theorem} Many measures with close transforms
:label: thm-helson-many-measures

For every integer $r\geq2$ and every real number $\varepsilon>0$ there is a number $\delta(r,\varepsilon)>0$ such that the following
statements hold for every compact Hausdorff abelian group $G$ and every compact set $K\subseteq G$.

1. Let $\mu\neq0$ be a regular complex Borel measure on $G$ that is carried by $K$ and satisfies
   $|\widehat\mu(\chi)|\le\delta(r,\varepsilon)\|\mu\|$ for every $\chi\in\widehat G$. There are pairwise disjoint compact sets
   $K_1,\dots,K_r\subseteq K$ and regular Borel probability measures $P_1,\dots,P_r$ on $G$ such that $P_i$ is carried by $K_i$ and
   $P_i\ll|\mu|$ for every $i$, and $\Delta(P_i,P_j)\le\varepsilon$ for all $i$ and $j$.
1. Suppose that there are no pairwise disjoint compact sets $K_1,\dots,K_r\subseteq K$ and regular Borel probability measures
   $P_1,\dots,P_r$ on $G$ such that $P_i$ is carried by $K_i$ for every $i$ and $\Delta(P_i,P_j)\le\varepsilon$ for all $i$ and $j$. Then
   $K$ is a Helson set, and $\alpha(K)\le1/\delta(r,\varepsilon)$.
1. The set $K$ is not a Helson set if and only if for every integer $r'\geq2$ and every $\varepsilon'>0$ there are pairwise disjoint compact
   sets $K_1,\dots,K_{r'}\subseteq K$ and regular Borel probability measures $P_1,\dots,P_{r'}$ on $G$ such that $P_i$ is carried by $K_i$
   for every $i$ and $\Delta(P_i,P_j)\le\varepsilon'$ for all $i$ and $j$.
:::

:::{prf:proof}
*Mutually singular measures.* We prove by induction on $r\geq2$ that for every $\varepsilon>0$ there is $\delta_r(\varepsilon)>0$ with the
following property: if $\mu\neq0$ is a regular complex Borel measure on a compact Hausdorff abelian group $G$ with
$|\widehat\mu(\chi)|\le\delta_r(\varepsilon)\|\mu\|$ for every $\chi$, then there are pairwise mutually singular regular Borel probability
measures $P_1,\dots,P_r$ on $G$ with $P_i\ll|\mu|$ for every $i$ and $\Delta(P_i,P_j)\le\varepsilon$ for all $i$ and $j$.

For $r=2$ let $\delta_2(\varepsilon)=\min(\frac\varepsilon8,\frac14)$. The property is {prf:ref}`prop-helson-set-dual-criterion`(3).

Suppose that the numbers $\delta_r(\varepsilon)$ are found for some $r\geq2$, and let $\varepsilon>0$. Let $\eta_{400}$ be the function of
{prf:ref}`lem-transfer-close-transforms` for $M=400$. Choose a number $t=t(\varepsilon)>0$ with

$$
t\le\frac1{4000000},\qquad8000\sqrt t\le\frac\varepsilon2,\qquad\eta_{400}(t)\le\min\Bigl(\frac12,\frac\varepsilon8\Bigr) ,
$$ (eq-helson-many-measures-choice)

and let $\delta_{r+1}(\varepsilon)=\delta_r(t)$. Let $\mu\neq0$ satisfy $|\widehat\mu(\chi)|\le\delta_r(t)\|\mu\|$ for every $\chi$. Then
there are pairwise mutually singular regular Borel probability measures $P_1,\dots,P_r\ll|\mu|$ with $\Delta(P_i,P_j)\le t$ for all $i$ and
$j$.

Let $B=1/(10\sqrt t)$. Then $B\geq200$ and $\Delta(P_1,P_2)\le t=1/(100B^2)$. Let $f$ be the function of
{prf:ref}`lem-splitting-close-transforms` for $P=P_1$ and $Q=P_2$, let $f_+=\max(f,0)$ and $f_-=\max(-f,0)$, and let $m_\pm=\int
f_\pm\,dP_1$. Then

$$
m_++m_-=\int_G|f|\,dP_1\geq\frac1{100},\qquad|m_+-m_-|=\Bigl|\int_Gf\,dP_1\Bigr|\le\frac1B\le\frac1{200} .
$$

So $m_+$ and $m_-$ are at least $\frac1{400}$. The measures $\nu_\pm=m_\pm^{-1}f_\pm P_1$ are regular Borel probability measures
({prf:ref}`lem-operations-on-close-transforms`(1)). They are mutually singular, because $f_+f_-=0$, and they are absolutely continuous with
respect to $P_1$. The number $\Delta(f_+P_1,f_-P_1)=\sup_\chi|\int f\chi\,dP_1|$ is at most $1/B$, and
{prf:ref}`lem-operations-on-close-transforms`(3) gives

$$
\Delta(\nu_+,\nu_-)\le\frac2{m_+B}\le\frac{800}B=8000\sqrt t\le\frac\varepsilon2 .
$$

Let $h=f_+/m_+$, so that $\nu_+=hP_1$ and $\int h^2\,dP_1\le400^2$. Let $2\le j\le r$. Since $\Delta(P_1,P_j)\le t$,
{prf:ref}`lem-transfer-close-transforms` gives a Borel function $u_j\geq0$ with $\int u_j^2\,dP_j\le400^2$ and
$\Delta(\nu_+,u_jP_j)\le\eta_{400}(t)\le\frac12$. The character $1$ shows that $|1-\int u_j\,dP_j|\le\frac12$, and so $u_jP_j\neq0$. Let
$P_j'$ be the probability measure $u_jP_j/\int u_j\,dP_j$. It is regular and absolutely continuous with respect to $P_j$. By
{prf:ref}`lem-operations-on-close-transforms`(3), with $\mu_1=\nu_+$ and $a_1=1$,

$$
\Delta(\nu_+,P_j')\le2\eta_{400}(t)\le\frac\varepsilon4 .
$$

The $r+1$ measures $\nu_-,\nu_+,P_2',\dots,P_r'$ are absolutely continuous with respect to $|\mu|$, and they are pairwise mutually singular,
by {prf:ref}`prop-mutually-singular-measures`(1), since $P_1,\dots,P_r$ are. The triangle inequality for $\Delta$ gives

$$
\Delta(\nu_-,P_j')\le\frac\varepsilon2+\frac\varepsilon4\le\varepsilon,\qquad\Delta(P_i',P_j')\le\frac\varepsilon4+\frac\varepsilon4\le\varepsilon .
$$

This completes the induction.

(1) Let $\delta(r,\varepsilon)=\delta_r(\frac\varepsilon2)$. If $\mu$ is as in (1), then the preceding part gives pairwise mutually singular
regular Borel probability measures $P_1,\dots,P_r\ll|\mu|$ with $\Delta(P_i,P_j)\le\frac\varepsilon2$. They are carried by $K$, because
$|\mu|(G\setminus K)=0$. We apply {prf:ref}`lem-operations-on-close-transforms`(4) with $\eta=\frac\varepsilon4$ and get measures $P_i'\ll
P_i$ that are carried by pairwise disjoint compact subsets of $K$ and satisfy
$\Delta(P_i',P_j')\le\frac\varepsilon2+2\cdot\frac\varepsilon4=\varepsilon$.

(2) By (1), every regular complex Borel measure $\mu\neq0$ on $G$ that is carried by $K$ satisfies
$\sup_\chi|\widehat\mu(\chi)|>\delta(r,\varepsilon)\|\mu\|$. So $\|\mu\|\le\delta(r,\varepsilon)^{-1}\sup_\chi|\widehat\mu(\chi)|$ for all
$\mu$ that are carried by $K$, and the assertion is {prf:ref}`prop-helson-set-dual-criterion`(2).

(3) If $K$ is not a Helson set, then the measures exist for all $r'$ and $\varepsilon'$ by (2). Conversely, if they exist for $r'=2$ and
every $\varepsilon'>0$, then $K$ is not a Helson set by {prf:ref}`prop-helson-set-dual-criterion`(5), because measures that are carried by
disjoint sets are mutually singular.
:::

% history

Helson proved in 1954 {cite:p}`Helson1954` that on a compact set with the property of {prf:ref}`def-helson-set` no measure other than $0$
has a transform that vanishes at infinity, as Graham and Hare report in their book of 2013 (Section 3.6, p. 65 of {cite}`GrahamHare2013`).
In the book, sets that carry no such measure are called sets of uniqueness in the weak sense, and it is noted that they have Haar measure
zero by the Riemann–Lebesgue lemma (Definition 2.7.11, p. 41 of {cite}`GrahamHare2013`). The proof in the book moves the transforms of
several mutually singular measures apart by multiplication with characters (Proposition 3.5.3, p. 63 of {cite}`GrahamHare2013`). The proof
of {prf:ref}`thm-helson-sets-vanishing-transforms` given above multiplies one measure by a sum of characters instead.

In 1966 Kahane recalled that a compact set is a Helson set if and only if the total variation of the measures on it is equivalent, as a
norm, to the supremum of the absolute values of their transforms (p. 88 of {cite}`Kahane1966`). He proved that a compact set that is not a
Helson set contains infinitely many pairwise disjoint sets whose closures are not Helson sets (Theorem 1, p. 89 of {cite}`Kahane1966`). For
sets of real numbers on which every bounded function is the restriction of an almost periodic function, he showed that the closure in the
Bohr compactification is a Helson set. It carries no nonzero measure whose transform vanishes at infinity, and so it has Haar measure zero,
which Hartman and Ryll-Nardzewski had obtained independently (Proposition 2, p. 88, Theorem 2, p. 90, and Theorem 3, p. 91 of
{cite}`Kahane1966`).

Varopoulos proved in 1970 that the union of two compact Helson sets is a Helson set if one of them is metrizable, and others removed this
condition soon afterwards, as Graham and Hare report {cite:p}`Varopoulos1970`, (Section 10.5, p. 185 of {cite}`GrahamHare2013`). Herz wrote
in 1972 that the proof of Varopoulos was extremely complicated. He gave a simpler one, for all Helson sets, which generalises an idea that
Drury had used in 1970 to prove that the union of two Sidon sets is a Sidon set (pp. 162–163 of {cite}`Drury1970`), and he bounded the
Helson constant of the union by an explicit function of the two Helson constants (p. 205 and Corollary, p. 207 of {cite}`Herz1972`). The
proof of his general form of Drury's lemma approximates a family of characters by a family that takes finitely many values, and then forms a
correlation in the parameter of the family (Drury's Lemma, pp. 211–213 of {cite}`Herz1972`). The correlation is already in Drury's note. For
a finite Sidon set $E$ and every family $\omega$ of signs on $E$, Drury takes a measure $\mu_\omega$ whose transform has the values $\omega$
on $E$, with a common bound for the norms. He replaces $\mu_\omega$ by the average of the measures $\mu_{\omega\lambda}*\mu_\lambda$ over
all families $\lambda$ of signs on $E$. The transform of the new measure still has the values $\omega$ on $E$, and at every character it is
a function of $\omega$ whose Fourier coefficients have a sum of absolute values with a bound that does not depend on the character (Lemma,
p. 162 of {cite}`Drury1970`).

Lupini's preprint of 2026, which has not been refereed, contains {prf:ref}`lem-splitting-close-transforms`,
{prf:ref}`lem-transfer-close-transforms`, and the third part of {prf:ref}`thm-helson-many-measures` (Theorem 4.1 and Lemmas 4.2 and 4.3 of
{cite}`LupiniSidon2026`). The proofs of these statements given above follow the preprint, which describes its splitting argument as an
adaptation of the method of Herz. The preprint applies the theorem to the closure of a Sidon set of integers in the Bohr compactification of
$\mathbb{Z}$. It bounds the Helson constant of the closure by a number that depends only on the Sidon constant, and it shows with
Rudin–Shapiro polynomials that the closure has Haar measure zero (Theorem 4.4 of {cite}`LupiniSidon2026`).
