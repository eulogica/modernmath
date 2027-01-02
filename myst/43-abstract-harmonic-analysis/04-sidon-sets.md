(sec-sidon-sets-harmonic-analysis)=
# Sidon sets in discrete abelian groups

In harmonic analysis, a Sidon set is a set of frequencies for which the size of a trigonometric polynomial controls its coefficients: the
sum of their absolute values is at most a constant times the maximum of the polynomial. For example, the set of the powers of $3$ has this
property with the constant $2$. If $p(t)=\sum_ja_je^{2\pi i3^jt}$ is a finite sum with complex coefficients, then
$\sum_j|a_j|\le2\max_t|p(t)|$. The set of all integers does not have the property, with any constant.

In additive number theory the same name is used for another notion. There a Sidon set, or $B_2$ set, is a set in which two sums of two
elements are equal only if they have the same summands. Neither of the two notions implies the other ({prf:ref}`ex-additive-sidon-sets`). To
avoid confusion, the sets of this page are also called *Fourier Sidon sets*.

This page contains, as its main results, the theorem that Sidon sets are the sets on which every bounded function is the restriction of a
Fourier–Stieltjes transform ({prf:ref}`thm-sidon-interpolation`); the theorem that quasi-independent sets are Sidon sets with an absolute
bound for the constant ({prf:ref}`prop-dissociated-sets-are-sidon`); the extraction of independent subsets that carry a fixed proportion of
arbitrary weights ({prf:ref}`thm-weighted-independent-extraction`); characterisations of the Sidon sets by subsets of proportional size,
with a proof for torsion-free groups ({prf:ref}`thm-sidon-sets-torsion-free`) and without proof for all groups
({prf:ref}`thm-pisier-characterisation-sidon`); and the theorem that the union of two Sidon sets is a Sidon set
({prf:ref}`cor-union-of-sidon-sets`).

It also contains the definition of Sidon sets and of their constants ({prf:ref}`def-sidon-set-harmonic-analysis`); the dependence of the
constants on the relations between the characters ({prf:ref}`lem-sidon-constants-and-relations`) and their elementary properties
({prf:ref}`prop-sidon-constant-elementary`); the constants of some sets of integers ({prf:ref}`ex-sidon-constants-of-integers`); the
characterisation by absolutely convergent Fourier series ({prf:ref}`prop-sidon-sets-absolute-convergence`); test polynomials for
quasi-independent sets ({prf:ref}`lem-quasi-independent-test-polynomial`); the definition of interpolation sets
({prf:ref}`def-interpolation-set`), their construction from approximate interpolation ({prf:ref}`prop-approximate-interpolation`), and the
fact that they are Sidon sets ({prf:ref}`prop-interpolation-sets-are-sidon`); the property that weighted subsets contain large independent
subsets ({prf:ref}`def-proportional-independence`, {prf:ref}`prop-proportional-independence-properties`) and the bounds that it gives for
the constants ({prf:ref}`lem-proportional-independence-sidon-constant` and {prf:ref}`prop-weighted-quasi-independence-sidon`); the powers of
an integer ({prf:ref}`ex-powers-sidon-constant`); a Sidon set that is not an interpolation set
({prf:ref}`ex-sidon-set-not-interpolation-set`); a bound for exponential moments ({prf:ref}`lem-sidon-exponential-moment`) and the
sparseness of Sidon sets in arithmetic progressions ({prf:ref}`cor-sidon-sets-in-progressions`); and the passage from equal to arbitrary
weights ({prf:ref}`lem-independent-extraction-from-levels`).

**Conventions.** Compact groups are Hausdorff. Throughout, $G$ is a compact abelian group, written additively, $m$ is its normalised Haar
measure, $\mathbb{S}=\{z\in\mathbb{C}:|z|=1\}$, and $\widehat G$ is the discrete group of the characters $\chi\colon G\to\mathbb{S}$,
written multiplicatively, with the neutral element $1$ and with $\chi^{-1}=\overline\chi$ ({prf:ref}`def-fourier-stieltjes-transform`). By
duality every abelian group is isomorphic to such a group $\widehat G$ ({prf:ref}`thm-pontryagin-van-kampen` and
{prf:ref}`cor-compact-discrete-duality`), so that the statements are about subsets of arbitrary abelian groups. The main example is
$G=\mathbb{T}=\mathbb{R}/\mathbb{Z}$. We write $e(t)=e^{2\pi ix}$ for $t=x+\mathbb{Z}$, and we identify the integer $n$ with the character
$t\mapsto e(nt)$. Then $\widehat{\mathbb{T}}=\mathbb{Z}$ ({prf:ref}`ex-characters-of-tori`), and the group operation is addition. For a
function $f$ on a set $X$ let $\|f\|_\infty=\sup_{x\in X}|f(x)|$, and let $\|f\|_\infty=0$ if $X=\varnothing$. If $w\colon F\to[0,\infty)$
is a function on a finite set and $A\subseteq F$, then $w(A)=\sum_{s\in A}w(s)$. The number of elements of a finite set $A$ is $|A|$, and
$\log$ is the natural logarithm. The word *quasi-independent* means $1$-independent in the sense of {prf:ref}`def-height-independent-set`.
The quasi-independent sets are exactly the dissociated sets of {prf:ref}`def-dissociated-set`, by
{prf:ref}`prop-height-independent-sets`(1). Other names for these notions are compared in {prf:ref}`rem-degrees-of-independence`.

(sec-sidon-constants)=
## Sidon sets and their constants

:::{prf:definition} Sidon set and its constants
:label: def-sidon-set-harmonic-analysis

Let $G$ be a compact Hausdorff abelian group.

1. For a nonempty finite set $F\subseteq\widehat G$ let

   $$
     \begin{aligned}
     \frac1{C(F)}&=\min_a\ \max_{x\in G}\Bigl|\sum_{\chi\in F}a_\chi\chi(x)\Bigr|,\\
     c(F)&=\min_a\ \max_{x\in G}\ \operatorname{Re}\sum_{\chi\in F}a_\chi\chi(x),
     \end{aligned}
   $$

   where $a=(a_\chi)_{\chi\in F}$ runs through the families of complex numbers with $\sum_{\chi\in F}|a_\chi|=1$. These families form a
   compact set, and both maxima change by at most $\sum_\chi|a_\chi-a'_\chi|$ if $a$ is replaced by $a'$, so that the minima exist. The
   first minimum is positive, because distinct characters are linearly independent ({prf:ref}`lem-orthogonality-of-characters-compact`(3)).
1. For an infinite set $E\subseteq\widehat G$ let $C(E)\in[0,\infty]$ be the supremum of the numbers $C(F)$, and let $c(E)$ be the infimum
   of the numbers $c(F)$, for the nonempty finite sets $F\subseteq E$. Let $C(\varnothing)=c(\varnothing)=1$.
1. A set $E\subseteq\widehat G$ is a *Sidon set* if $C(E)<\infty$, and it is *$C$-Sidon* if $C(E)\le C$. The number $C(E)$ is the *Sidon
   constant* of $E$, and we call $c(E)$ the *real-part constant* of $E$.

For a nonempty finite set $F$ of integers, considered as characters of $\mathbb{T}$, the sums in (1) are the functions $t\mapsto\sum_{n\in
F}a_ne(nt)$ with $t\in\mathbb{T}$.
:::

By homogeneity $C(F)$ is the least number $C$, and $c(F)$ is the greatest real number $c$, such that

$$
\sum_{\chi\in F}|a_\chi|\le C\,\max_{x\in G}\Bigl|\sum_{\chi\in F}a_\chi\chi(x)\Bigr|\qquad\text{and}\qquad
c\sum_{\chi\in F}|a_\chi|\le\max_{x\in G}\ \operatorname{Re}\sum_{\chi\in F}a_\chi\chi(x)
$$

for all families $(a_\chi)_{\chi\in F}$ of complex numbers. The next lemma shows that both constants can be read off from the relations
between the characters.

:::{prf:lemma} The constants depend only on the relations
:label: lem-sidon-constants-and-relations

Let $G$ be a compact Hausdorff abelian group, and let $F\subseteq\widehat G$ be a nonempty finite set. Let $L$ be the group of the families
$b=(b_\chi)_{\chi\in F}$ of integers with $\prod_{\chi\in F}\chi^{b_\chi}=1$, and let $K$ be the set of the families $z=(z_\chi)_{\chi\in
F}$ in $\mathbb{S}^F$ with $\prod_{\chi\in F}z_\chi^{b_\chi}=1$ for all $b\in L$. Then $K=\{(\chi(x))_{\chi\in F}:x\in G\}$, and

$$
\frac1{C(F)}=\min_a\ \max_{z\in K}\Bigl|\sum_{\chi\in F}a_\chi z_\chi\Bigr|,\qquad
c(F)=\min_a\ \max_{z\in K}\ \operatorname{Re}\sum_{\chi\in F}a_\chi z_\chi,
$$

where $a$ runs through the families of complex numbers with $\sum_{\chi\in F}|a_\chi|=1$. In particular, $C(F)$ and $c(F)$ depend only on
the group $L$.
:::

:::{prf:proof}
The map $\Phi\colon G\to\mathbb{S}^F$, $\Phi(x)=(\chi(x))_{\chi\in F}$, is a continuous homomorphism, so $\Phi(G)$ is a compact subgroup of
$\mathbb{S}^F$, and it is contained in $K$. Let $z\in\mathbb{S}^F\setminus\Phi(G)$. The quotient $\mathbb{S}^F/\Phi(G)$ is a compact
Hausdorff abelian group ({prf:ref}`prop-quotient-groups`), and its characters separate its points
({prf:ref}`thm-characters-separate-points`). So there is a character $\eta$ of $\mathbb{S}^F$ with $\eta=1$ on $\Phi(G)$ and $\eta(z)\neq1$.
The group $\mathbb{S}^F$ is isomorphic to $\mathbb{T}^F$ ({prf:ref}`thm-circle-isomorphism`), so by {prf:ref}`ex-characters-of-tori` there
is $b\in\mathbb{Z}^F$ with $\eta(y)=\prod_\chi y_\chi^{b_\chi}$ for all $y\in\mathbb{S}^F$. Since $\eta\circ\Phi=1$, we have $b\in L$, and
$\prod_\chi z_\chi^{b_\chi}=\eta(z)\neq1$ shows that $z\notin K$. Hence $K=\Phi(G)$, and the formulas are the definitions of $C(F)$ and
$c(F)$.
:::

:::{prf:proposition} Elementary properties of the constants
:label: prop-sidon-constant-elementary

Let $G$ be a compact Hausdorff abelian group, let $E\subseteq\widehat G$, let $\psi\in\widehat G$, and let $1/\infty=0$.

1. We have $c(E)\le1/C(E)\le1$. If $F\subseteq\widehat G$ is finite and nonempty, then $C(F)\le\sqrt{|F|}$. So finite sets of characters are
   Sidon sets.
1. If $E'\subseteq E$, then $C(E')\le C(E)$ and $c(E')\geq c(E)$. So subsets of Sidon sets are Sidon sets.
1. Let $\psi E=\{\psi\chi:\chi\in E\}$ and $E^{-1}=\{\chi^{-1}:\chi\in E\}$. Then $C(\psi E)=C(E)=C(E^{-1})$ and $c(E^{-1})=c(E)$. Moreover
   $C(E\cup\{\psi\})\le2C(E)+1$.
1. Let $G'$ be a compact Hausdorff abelian group, and let $\varphi\colon\widehat G\to\widehat{G'}$ be a homomorphism that is injective on
   the subgroup generated by $E$. Then $C(\varphi(E))=C(E)$ and $c(\varphi(E))=c(E)$. In particular, if $E$ is a set of integers and
   $q\neq0$ and $r$ are integers, then the set $\{qn+r:n\in E\}$ has the same Sidon constant as $E$, and for $r=0$ also the same real-part
   constant.
1. Let $\sigma\colon E\to\{-1,1\}$ be a function such that the map $\chi\mapsto\chi^{\sigma(\chi)}$ is injective on $E$, and let $E_\sigma$
   be its image. Then $c(E_\sigma)=c(E)$.
1. Let $F\subseteq\widehat G$ be finite and nonempty. Then $c(F)>0$ if and only if $1\notin F$ and $\chi^{-1}\notin F$ for every $\chi\in
   F$. So $c(E)\le0$ if $E$ contains $1$, an element of order $2$, or an element together with its inverse.
:::

:::{prf:proof}
(1) Let $F$ be finite and nonempty, let $\sum_{\chi\in F}|a_\chi|=1$, and let $p=\sum_{\chi\in F}a_\chi\chi$. Since
$\operatorname{Re}p\le|p|\le1$, we have $c(F)\le1/C(F)\le1$. By the Cauchy–Schwarz inequality and
{prf:ref}`lem-orthogonality-of-characters-compact`(3)

$$
1=\sum_{\chi\in F}|a_\chi|\le\sqrt{|F|}\Bigl(\sum_{\chi\in F}|a_\chi|^2\Bigr)^{1/2}=\sqrt{|F|}\Bigl(\int|p|^2\,dm\Bigr)^{1/2}
\le\sqrt{|F|}\,\|p\|_\infty ,
$$

and so $C(F)\le\sqrt{|F|}$. For infinite $E$ the infimum of the numbers $1/C(F)$ is $1/C(E)$, so the first claim follows from the finite
case, and for $E=\varnothing$ it is trivial.

(2) If $F'\subseteq F$ are finite and nonempty, then a family on $F'$ becomes a family on $F$ with the same sums if we add coefficients $0$.
So $C(F')\le C(F)$ and $c(F')\geq c(F)$. In particular, for finite $E$ the numbers $C(E)$ and $c(E)$ are also the supremum and the infimum
over the nonempty finite subsets of $E$, as for infinite $E$, and the claim follows. If $E'=\varnothing$, we use (1).

(3) Since $|\psi|=1$, the sums $\sum_\chi a_\chi\psi\chi$ and $\sum_\chi a_\chi\chi$ have the same absolute value at each point. Moreover
$\sum_\chi a_\chi\chi(-x)=\sum_\chi a_\chi\chi^{-1}(x)$, and $-x$ runs through $G$ with $x$. This gives the equations. For the last claim we
may multiply $E$ and $\psi$ by $\psi^{-1}$, and so we may assume that $\psi=1$. We may also assume that $1\notin E$. Let $F\subseteq
E\cup\{1\}$ be finite and nonempty, let $p=\sum_{\chi\in F}a_\chi\chi$, and let $a_1=0$ if $1\notin F$. By
{prf:ref}`lem-orthogonality-of-characters-compact`(1) $|a_1|=|\int p\,dm|\le\|p\|_\infty$. So $\|p-a_1\|_\infty\le2\|p\|_\infty$, and

$$
\sum_{\chi\in F}|a_\chi|\le|a_1|+C(E)\,\|p-a_1\|_\infty\le(1+2C(E))\,\|p\|_\infty .
$$

(4) Let $F\subseteq E$ be finite and nonempty. Then $\varphi$ is injective on $F$, and for $b\in\mathbb{Z}^F$ we have $\prod_{\chi\in
F}\varphi(\chi)^{b_\chi}=1$ if and only if $\prod_{\chi\in F}\chi^{b_\chi}=1$. So $F$ and $\varphi(F)$ have the same group of relations if
we identify $\chi$ with $\varphi(\chi)$, and by {prf:ref}`lem-sidon-constants-and-relations` they have the same constants. The nonempty
finite subsets of $\varphi(E)$ are the sets $\varphi(F)$. The multiplication by $q\neq0$ is an injective homomorphism of $\mathbb{Z}$, and
for the translation by $r$ we use (3).

(5) Since $\operatorname{Re}(a\overline\chi)=\operatorname{Re}(\overline a\chi)$ for $a\in\mathbb{C}$, a sum $\sum_{\chi\in
F}a_\chi\chi^{\sigma(\chi)}$ has the same real part as the sum $\sum_{\chi\in F}a'_\chi\chi$, where $a'_\chi=a_\chi$ if $\sigma(\chi)=1$ and
$a'_\chi=\overline{a_\chi}$ if $\sigma(\chi)=-1$, and $|a'_\chi|=|a_\chi|$. So the sets $F$ and $F_\sigma$ have the same real-part constant
for every nonempty finite $F\subseteq E$.

(6) If $1\in F$, let $a_1=-1$ and $a_\chi=0$ for $\chi\neq1$. The real part of the sum is $-1$, so $c(F)<0$. Suppose that $\chi$ and
$\chi^{-1}$ belong to $F$. If $\chi\neq\chi^{-1}$, then the sum $\frac i2\chi+\frac i2\chi^{-1}=i\operatorname{Re}\chi$ has the real part
$0$. If $\chi=\chi^{-1}$, then $\chi$ has real values, and $i\chi$ has the real part $0$. So $c(F)\le0$ in both cases. Conversely, let $F$
have the stated property, let $\sum_{\chi\in F}|a_\chi|=1$, and let $u=\operatorname{Re}\sum_{\chi\in F}a_\chi\chi$. The characters $\chi$
and $\chi^{-1}$ with $\chi\in F$ are $2|F|$ distinct characters different from $1$, and

$$
u=\sum_{\chi\in F}\Bigl(\frac{a_\chi}2\chi+\frac{\overline{a_\chi}}2\chi^{-1}\Bigr) .
$$

So $\int u\,dm=0$ and $\int|u|\,dm\geq|\int u\,\overline\chi\,dm|=\frac12|a_\chi|$ for every $\chi\in F$, and hence $\int|u|\,dm>0$. If we
had $u\le0$, then $\int|u|\,dm=-\int u\,dm=0$. So $\max_xu(x)>0$ for each of these families $a$, and the minimum $c(F)$ is positive. The
last claim follows with (2), applied to $F=\{\chi,\chi^{-1}\}$ or $F=\{1\}$.
:::

The properties in (3) and (5) show the difference between the two constants. The Sidon constant does not change under translations, and the
real-part constant does not change if single elements are replaced by their inverses. The next example shows that the real-part constant can
change under translations.

:::{prf:example} Constants of some sets of integers
:label: ex-sidon-constants-of-integers

1. If $n$ and $n'$ are integers, then $C(\{n,n'\})=1$. If $n\neq0$, then $c(\{n,-n\})=0$. For the translate $\{2n,0\}$ of this set
   $c(\{2n,0\})=-1$.
1. For every integer $N\geq1$

   $$
     \tfrac12\sqrt N\le C(\{1,2,\dots,N\})\le\sqrt N .
   $$

   So a set of integers that contains arbitrarily long arithmetic progressions, such as $\mathbb{Z}$, is not a Sidon set.
:::

:::{prf:proof}
(1) Let $n\neq n'$. Then $|ae(nt)+a'e(n't)|=|a+a'e((n'-n)t)|$, and $e((n'-n)t)$ takes all values in $\mathbb{S}$. So the maximum is
$|a|+|a'|$, and $C(\{n,n'\})=1$. For $n=n'$ this is trivial. Let $n\neq0$. By {prf:ref}`prop-sidon-constant-elementary`(6)
$c(\{n,-n\})\le0$. On the other hand, every sum $ae(nt)+a'e(-nt)$ has the integral $0$, so the maximum of its real part is not negative. For
$\{2n,0\}$ the coefficients $0$ and $-1$ give $c\le-1$, and the real part of a sum with $\sum|a_\chi|=1$ is at least $-1$.

(2) The upper bound is {prf:ref}`prop-sidon-constant-elementary`(1). Let $k\geq0$ be the integer with $2^k\le N<2^{k+1}$. By
{prf:ref}`lem-rudin-shapiro-polynomials`, applied to the character $z(t)=e(t)$ of $\mathbb{T}$, there is a sum
$R=\sum_{j=0}^{2^k-1}\varepsilon_jz^j$ with $\varepsilon_j\in\{-1,1\}$ and $2^k\geq2^{(k-1)/2}\|R\|_\infty$. The function $zR$ has the
frequencies $1,\dots,2^k$ and the same maximum of the absolute value. So
$C(\{1,\dots,2^k\})\geq2^{(k-1)/2}=\frac12\sqrt{2^{k+1}}>\frac12\sqrt N$, and the lower bound follows with
{prf:ref}`prop-sidon-constant-elementary`(2). An arithmetic progression $\{r+q,r+2q,\dots,r+Nq\}$ with $q\neq0$ has the same Sidon constant
as $\{1,\dots,N\}$ by {prf:ref}`prop-sidon-constant-elementary`(4), so the last claim follows from
{prf:ref}`prop-sidon-constant-elementary`(2).
:::

(sec-sidon-interpolation)=
## Interpolation by Fourier–Stieltjes transforms

:::{prf:theorem} Sidon sets are the sets of interpolation by Fourier–Stieltjes transforms
:label: thm-sidon-interpolation

Let $G$ be a compact Hausdorff abelian group, and let $E\subseteq\widehat G$.

1. Let $C\geq1$. We have $C(E)\le C$ if and only if for every bounded function $\varphi\colon E\to\mathbb{C}$ there is a regular complex
   Borel measure $\mu$ on $G$ with $\widehat\mu(\chi)=\varphi(\chi)$ for all $\chi\in E$ and $\|\mu\|\le C\,\|\varphi\|_\infty$.
1. The set $E$ is a Sidon set if and only if for every bounded function $\varphi\colon E\to\mathbb{C}$ there is a regular complex Borel
   measure $\mu$ on $G$ with $\widehat\mu(\chi)=\varphi(\chi)$ for all $\chi\in E$.
1. Let $E$ be nonempty, let $B\geq0$ and $0\le q<1$, and suppose that for every function $\varphi\colon E\to\mathbb{S}$ there is a regular
   complex Borel measure $\mu$ on $G$ with $\|\mu\|\le B$ and $|\varphi(\chi)-\widehat\mu(\chi)|\le q$ for all $\chi\in E$. Then $C(E)\le
   B/(1-q)$.
:::

:::{prf:proof}
(1) Suppose that $C(E)\le C$, and let $\varphi\colon E\to\mathbb{C}$ be bounded. Let $V\subseteq C(G,\mathbb{C})$ be the space of the finite
sums $\sum_{\chi\in F}a_\chi\overline\chi$ with $F\subseteq E$. Since distinct characters are linearly independent
({prf:ref}`lem-orthogonality-of-characters-compact`(3)), there is a linear functional $g$ on $V$ with $g(\overline\chi)=\varphi(\chi)$ for
$\chi\in E$, and

$$
\begin{aligned}
\Bigl|g\Bigl(\sum_{\chi\in F}a_\chi\overline\chi\Bigr)\Bigr|&\le\|\varphi\|_\infty\sum_{\chi\in F}|a_\chi|
\le C\,\|\varphi\|_\infty\Bigl\|\sum_{\chi\in F}\overline{a_\chi}\chi\Bigr\|_\infty\\
&=C\,\|\varphi\|_\infty\Bigl\|\sum_{\chi\in F}a_\chi\overline\chi\Bigr\|_\infty .
\end{aligned}
$$

By the Hahn–Banach theorem ({prf:ref}`thm-hahn-banach`) $g$ extends to a continuous linear functional on $C(G,\mathbb{C})$ whose norm is at
most $C\|\varphi\|_\infty$, and by {prf:ref}`thm-riesz-representation` this functional is $f\mapsto\int f\,d\mu$ for a regular complex Borel
measure $\mu$ with $\|\mu\|\le C\|\varphi\|_\infty$. Then $\widehat\mu(\chi)=\int\overline\chi\,d\mu=\varphi(\chi)$ for $\chi\in E$.

The converse is the case $B=C$ and $q=0$ of (3) if $E\neq\varnothing$, since functions with values in $\mathbb{S}$ are bounded by $1$. For
$E=\varnothing$ we have $C(E)=1\le C$.

(3) Let $F\subseteq E$ be finite and nonempty, let $a_\chi\in\mathbb{C}$ for $\chi\in F$, and let $p=\sum_{\chi\in F}a_\chi\chi$. For
$\chi\in F$ let $\varphi(\chi)\in\mathbb{S}$ be a number with $\overline{a_\chi}\varphi(\chi)=|a_\chi|$, and let $\varphi(\chi)=1$ for
$\chi\in E\setminus F$. Let $\mu$ be a measure as in the assumption. Then $\int\overline p\,d\mu=\sum_{\chi\in
F}\overline{a_\chi}\,\widehat\mu(\chi)$, and so

$$
\sum_{\chi\in F}|a_\chi|=\sum_{\chi\in F}\overline{a_\chi}\bigl(\varphi(\chi)-\widehat\mu(\chi)\bigr)+\int\overline p\,d\mu
\le q\sum_{\chi\in F}|a_\chi|+B\,\|p\|_\infty .
$$

Here we used that $|\int\overline p\,d\mu|\le\|p\|_\infty\|\mu\|$ ({prf:ref}`cor-integrals-for-complex-measures`(3)). Hence
$\sum_\chi|a_\chi|\le\frac B{1-q}\|p\|_\infty$, and $C(F)\le\frac B{1-q}$. This holds for all $F$, and the claim follows.

(2) If $E$ is a Sidon set, we apply (1) with $C=C(E)$. For the converse let $M(G)$ be the Banach space of the regular complex Borel measures
on $G$, which is the dual space of $C(G,\mathbb{C})$ by {prf:ref}`thm-riesz-representation`, and let $\ell^\infty(E)$ be the space of the
bounded functions on $E$ with the norm $\|\cdot\|_\infty$. It is a Banach space, since uniform limits of bounded functions are bounded. The
map $T\colon M(G)\to\ell^\infty(E)$ that restricts $\widehat\mu$ to $E$ is linear, and $\|T\mu\|_\infty\le\|\mu\|$
({prf:ref}`prop-fourier-coefficients-properties`(1)). By assumption $T$ is surjective. By the open mapping theorem
({prf:ref}`thm-open-mapping`) there is $\delta\in(0,1]$ such that every $\varphi\in\ell^\infty(E)$ with $\|\varphi\|_\infty<\delta$ is
$T\mu$ for some $\mu$ with $\|\mu\|<1$. For an arbitrary bounded function $\varphi\neq0$ we apply this to
$\frac\delta{2\|\varphi\|_\infty}\varphi$ and obtain $\varphi=T\mu$ with $\|\mu\|\le\frac2\delta\|\varphi\|_\infty$. So
$C(E)\le\frac2\delta$ by (1).
:::

The next characterisation is the property for which these sets were first studied.

:::{prf:proposition} Sidon sets and absolutely convergent Fourier series
:label: prop-sidon-sets-absolute-convergence

Let $G$ be a compact Hausdorff abelian group, let $E\subseteq\widehat G$, and let $C_E(G)$ be the space of the continuous functions $f\colon
G\to\mathbb{C}$ with $\widehat f(\chi)=0$ for all $\chi\in\widehat G\setminus E$.

1. If $E$ is a Sidon set, then every $f\in C_E(G)$ has an absolutely convergent Fourier series, and $\sum_{\chi\in E}|\widehat f(\chi)|\le
   C(E)\,\|f\|_\infty$.
1. If every $f\in C_E(G)$ has an absolutely convergent Fourier series, then $E$ is a Sidon set.
:::

:::{prf:proof}
Let $m$ be the normalised Haar measure of $G$.

(1) Let $F\subseteq E$ be finite, and let $0<\varepsilon<1$. The set $U$ of the points $y\in G$ with $|\chi(y)-1|<\varepsilon$ for all
$\chi\in F$ is an open neighbourhood of $0$. By {prf:ref}`lem-positive-definite-bumps`(2) there is a function $k\in A(G)$ with $k\geq0$,
with $k=0$ off $U$, with $\widehat k\geq0$, and with $\widehat k(1)>0$. Let $h=k/\widehat k(1)$. Then $h\geq0$, $\int h\,dm=1$, the numbers
$\widehat h(\chi)\geq0$ are summable, and $h=\sum_{\chi\in\widehat G}\widehat h(\chi)\chi$ uniformly
({prf:ref}`prop-absolutely-convergent-fourier-series`(1)). For $\chi\in F$

$$
|1-\widehat h(\chi)|=\Bigl|\int_Uh(y)\bigl(1-\overline{\chi(y)}\bigr)\,dm(y)\Bigr|\le\varepsilon .
$$

For $x\in G$ let $f_h(x)=\int f(x-y)h(y)\,dm(y)$. Then $|f_h(x)|\le\|f\|_\infty$. We integrate the uniformly convergent series of $h$ term
by term and substitute $x-y$ for $y$, which does not change the integral ({prf:ref}`prop-haar-measure-compact-abelian`(1)). This gives

$$
f_h(x)=\sum_{\chi\in\widehat G}\widehat h(\chi)\int f(y)\chi(x-y)\,dm(y)=\sum_{\chi\in E}\widehat h(\chi)\widehat f(\chi)\chi(x) .
$$

The last series converges uniformly in $x$, because $|\widehat f(\chi)|\le\|f\|_\infty$. So for every $\eta>0$ there is a finite set $F'$
with $F\subseteq F'\subseteq E$ and $\|f_h-\sum_{\chi\in F'}\widehat h(\chi)\widehat f(\chi)\chi\|_\infty\le\eta$. The definition of $C(E)$
yields

$$
(1-\varepsilon)\sum_{\chi\in F}|\widehat f(\chi)|\le\sum_{\chi\in F'}\widehat h(\chi)|\widehat f(\chi)|\le C(E)\,(\|f\|_\infty+\eta) .
$$

We let $\eta$ and then $\varepsilon$ tend to $0$, and obtain $\sum_{\chi\in F}|\widehat f(\chi)|\le C(E)\|f\|_\infty$ for every finite
$F\subseteq E$.

(2) The space $C_E(G)$ is closed in $C(G,\mathbb{C})$, since $f\mapsto\widehat f(\chi)$ is continuous for the norm $\|\cdot\|_\infty$. So it
is a Banach space. The space $A_E$ of the functions $f\in A(G)$ with $\widehat f=0$ off $E$ is isometrically isomorphic to the Banach space
$\ell^1(E)$ of the summable families on $E$ by {prf:ref}`prop-absolutely-convergent-fourier-series`(1). The inclusion $A_E\to C_E(G)$ is
injective, it is bounded since $\|f\|_\infty\le\|f\|_A$, and it is surjective by assumption. By the inverse mapping theorem
({prf:ref}`cor-inverse-mapping`(1)) there is $C<\infty$ with $\|f\|_A\le C\|f\|_\infty$ for all $f\in C_E(G)$. For $f=\sum_{\chi\in
F}a_\chi\chi$ with a finite set $F\subseteq E$ this says that $\sum_{\chi\in F}|a_\chi|\le C\|f\|_\infty$
({prf:ref}`lem-orthogonality-of-characters-compact`(3)). So $C(E)\le\max(C,1)$.
:::

(sec-quasi-independent-sets-are-sidon)=
## Quasi-independent sets

Let $A$ be a finite quasi-independent set of characters. The product $\prod_{\chi\in A}(1+s\operatorname{Re}(w_\chi\chi))$ with numbers
$w_\chi\in\mathbb{S}$ is a Riesz product. Its coefficients at the characters of $A$ contain a term that is linear in $s$ and, in general,
further terms of higher order, because $\chi\in A$ can also be a product of other elements of $A$ and their inverses. The following lemma
removes the terms of the second order by averaging over a rotation of all the numbers $w_\chi$.

:::{prf:lemma} Test polynomials for quasi-independent sets
:label: lem-quasi-independent-test-polynomial

Let $G$ be a compact Hausdorff abelian group with normalised Haar measure $m$, let $A\subseteq\widehat G$ be a finite quasi-independent set,
let $w_\chi\in\mathbb{C}$ with $|w_\chi|=1$ for $\chi\in A$, and let $0\le s\le1$. There is a trigonometric polynomial $g$ on $G$ with
$\int_G|g|\,dm\le1$ such that

$$
\begin{aligned}
\Bigl|\int_Gg\chi\,dm-\frac s2\overline{w_\chi}\Bigr|&\le\frac{s^3}2&&\text{for }\chi\in A,\\
\Bigl|\int_Gg\chi\,dm\Bigr|&\le s^3&&\text{for }\chi\in\widehat G\setminus A .
\end{aligned}
$$
:::

:::{prf:proof}
For $b\in\{-1,0,1\}^A$ let $\psi_b=\prod_{\chi\in A}\chi^{b_\chi}$ and $w^b=\prod_{\chi\in A}w_\chi^{b_\chi}$, let $k(b)$ be the number of
$\chi\in A$ with $b_\chi\neq0$, and let $\sigma(b)=\sum_{\chi\in A}b_\chi$. For $t\in\mathbb{T}$ the function

$$
R_t=\prod_{\chi\in A}\bigl(1+s\operatorname{Re}(e(t)w_\chi\chi)\bigr)=\sum_{b\in\{-1,0,1\}^A}e(\sigma(b)t)\Bigl(\frac s2\Bigr)^{k(b)}w^b\psi_b
$$

is nonnegative, and $\int_GR_t\,dm=1$ by {prf:ref}`prop-riesz-product`(4). Let

$$
g(x)=\int_{\mathbb{T}}e(t)R_t(x)\,dt\qquad(x\in G),
$$

where $dt$ is the normalised Haar measure of $\mathbb{T}$. The integral of $e((1+\sigma(b))t)$ is $1$ if $\sigma(b)=-1$, and $0$ otherwise
({prf:ref}`lem-orthogonality-of-characters-compact`(1)). So $g$ is the trigonometric polynomial

$$
g=\sum_{b:\,\sigma(b)=-1}\Bigl(\frac s2\Bigr)^{k(b)}w^b\psi_b .
$$

Since $|g(x)|\le\int_{\mathbb{T}}R_t(x)\,dt$ and the function $(t,x)\mapsto R_t(x)$ is a finite sum of products of continuous functions of
$t$ and of $x$, Fubini's theorem gives $\int_G|g|\,dm\le\int_{\mathbb{T}}\int_GR_t\,dm\,dt=1$.

Let $\chi\in\widehat G$, and let $B_\chi$ be the set of all $b\in\{-1,0,1\}^A$ with $\sigma(b)=-1$ and $\psi_b=\chi^{-1}$. By
{prf:ref}`lem-orthogonality-of-characters-compact`(1) $\int g\chi\,dm=\sum_{b\in B_\chi}(\frac s2)^{k(b)}w^b$. For $b\in B_\chi$ the number
$k(b)$ is odd, because it has the same parity as $\sigma(b)=-1$. If $k(b)=1$, then $\psi_b=\eta^{-1}$ for the only $\eta\in A$ with
$b_\eta\neq0$, and so $\eta=\chi$. Hence there is a $b\in B_\chi$ with $k(b)=1$ if and only if $\chi\in A$, and then it is unique. We call
it $b^\chi$. Its term is $\frac s2\overline{w_\chi}$. All other $b\in B_\chi$ satisfy $k(b)\geq3$, and their terms have absolute values
$(\frac s2)^{k(b)}\le s^32^{-k(b)}$. Now the case $s=1$ and $w_\chi=1$ of the expansion above, with $t=0$, shows that

$$
\begin{aligned}
\sum_{b\in B_\chi}2^{-k(b)}&\le\sum_{b:\,\psi_b=\chi^{-1}}2^{-k(b)}=\int_G\chi\prod_{\eta\in A}(1+\operatorname{Re}\eta)\,dm\\
&\le\int_G\prod_{\eta\in A}(1+\operatorname{Re}\eta)\,dm=1 .
\end{aligned}
$$

For $\chi\notin A$ this is the claim. For $\chi\in A$ the term of $b^\chi$ on the left is $\frac12$, so that the sum over the other elements
of $B_\chi$ is at most $\frac12$, and the claim follows.
:::

:::{prf:proposition} Quasi-independent sets are Sidon sets
:label: prop-dissociated-sets-are-sidon

Let $G$ be a compact Hausdorff abelian group, and let $E\subseteq\widehat G$ be quasi-independent.

1. We have $C(E)\le3\sqrt3$. So $E$ is a Sidon set.
1. If no element of $E$ has the order $2$, for example if $G=\mathbb{T}$ and $E$ is a quasi-independent set of integers, then
   $c(E)\geq\frac18$.
:::

:::{prf:proof}
For $E=\varnothing$ both claims hold by definition. Let $F\subseteq E$ be finite and nonempty. It is quasi-independent
({prf:ref}`prop-height-independent-sets`(2)). Let $\sum_{\chi\in F}|a_\chi|=1$, let $p=\sum_{\chi\in F}a_\chi\chi$, and choose
$w_\chi\in\mathbb{S}$ with $a_\chi\overline{w_\chi}=|a_\chi|$ for $\chi\in F$. Let $m$ be the normalised Haar measure of $G$.

(1) Let $g$ be the polynomial of {prf:ref}`lem-quasi-independent-test-polynomial` for $A=F$ and $s=1/\sqrt3$. Then

$$
\begin{aligned}
\|p\|_\infty&\geq\Bigl|\int gp\,dm\Bigr|=\Bigl|\sum_{\chi\in F}a_\chi\int g\chi\,dm\Bigr|\\
&\geq\frac s2\sum_{\chi\in F}|a_\chi|-\frac{s^3}2\sum_{\chi\in F}|a_\chi|=\frac{s-s^3}2=\frac1{3\sqrt3} .
\end{aligned}
$$

(2) Let $R=\prod_{\chi\in F}(1+\frac12\operatorname{Re}(w_\chi\chi))$. By {prf:ref}`prop-riesz-product`(4) $R\geq0$ and $\int R\,dm=1$. With
the notation $\psi_b$, $w^b$, and $k(b)$ for $b\in\{-1,0,1\}^F$ of the proof of {prf:ref}`lem-quasi-independent-test-polynomial`, where
$A=F$, we have $R=\sum_b4^{-k(b)}w^b\psi_b$, and so, for $\chi\in F$,

$$
\int R\chi\,dm=\sum_{b\in D_\chi}4^{-k(b)}w^b\qquad\text{with }D_\chi=\{b\in\{-1,0,1\}^F:\psi_b=\chi^{-1}\} .
$$

The set $D_\chi$ contains the $b$ with $b_\chi=-1$ and $b_\eta=0$ for $\eta\neq\chi$, whose term is $\frac14\overline{w_\chi}$. We claim
that $k(b)\geq2$ for every other $b\in D_\chi$. If $k(b)=0$, then $\chi=1$, but $1\notin E$ by {prf:ref}`prop-height-independent-sets`(2).
If $k(b)=1$ and $b$ is not the element named before, then $\psi_b=\eta$ with $\eta\in F$, and so $\chi\eta=1$. For $\eta=\chi$ the order of
$\chi$ would be $2$, and for $\eta\neq\chi$ this would be a nontrivial relation in the quasi-independent set $F$. This proves the claim.
Hence $4^{-k(b)}\le\frac14\cdot2^{-k(b)}$ for the other elements of $D_\chi$. As in the proof of
{prf:ref}`lem-quasi-independent-test-polynomial`, $\sum_{b\in D_\chi}2^{-k(b)}=\int\chi\prod_{\eta\in F}(1+\operatorname{Re}\eta)\,dm\le1$,
and the named element contributes $\frac12$ to this sum. So $|\int R\chi\,dm-\frac14\overline{w_\chi}|\le\frac18$, and

$$
\max_{x\in G}\operatorname{Re}p(x)\geq\int R\operatorname{Re}p\,dm=\operatorname{Re}\sum_{\chi\in F}a_\chi\int R\chi\,dm
\geq\Bigl(\frac14-\frac18\Bigr)\sum_{\chi\in F}|a_\chi|=\frac18 .
$$

Thus $c(F)\geq\frac18$ for every nonempty finite $F\subseteq E$. All elements of $\mathbb{Z}$ except $0$ have infinite order.
:::

The assumption on the order in (2) is needed. If $\chi$ has the order $2$, then the set $\{\chi\}$ is quasi-independent, but
$c(\{\chi\})\le0$ by {prf:ref}`prop-sidon-constant-elementary`(6).

(sec-interpolation-sets-sidon)=
## Interpolation sets

:::{prf:definition} Interpolation set
:label: def-interpolation-set

Let $G$ be a compact Hausdorff abelian group. A set $E\subseteq\widehat G$ is an *interpolation set*, or an *$I_0$ set*, if for every
bounded function $\varphi\colon E\to\mathbb{C}$ there is a family $(c_x)_{x\in G}$ of complex numbers with $\sum_{x\in G}|c_x|<\infty$ and

$$
\varphi(\chi)=\sum_{x\in G}c_x\chi(x)\qquad(\chi\in E) .
$$

In particular, a set $E$ of integers, considered as characters of $\mathbb{T}$, is an interpolation set if every bounded function on $E$ has
the form $\varphi(n)=\sum_{t\in\mathbb{T}}c_te(nt)$ with $\sum_{t\in\mathbb{T}}|c_t|<\infty$.
:::

The function $\chi\mapsto\sum_xc_x\chi(x)$ on $\widehat G$ is the Fourier–Stieltjes transform of the discrete measure
$\sum_xc_x\delta_{-x}$, where $\delta_y$ is the unit mass at $y$. For sets of integers the functions $n\mapsto e(nt)$ are the restrictions
of the characters of the Bohr compactification of $\mathbb{Z}$ (compare {prf:ref}`ex-bohr-integers`). So $E\subseteq\mathbb{Z}$ is an
interpolation set if and only if every bounded function on $E$ extends to a continuous function on the Bohr compactification with an
absolutely convergent Fourier series.

:::{prf:proposition} Interpolation from approximate interpolation
:label: prop-approximate-interpolation

Let $G$ be a compact Hausdorff abelian group, let $E\subseteq\widehat G$, and let $B\geq0$ and $0\le q<1$. Suppose that for every function
$\varphi\colon E\to\mathbb{C}$ with $|\varphi|=1$ there is a family $(c_x)_{x\in G}$ of complex numbers with $\sum_{x\in G}|c_x|\le B$ and

$$
\Bigl|\varphi(\chi)-\sum_{x\in G}c_x\chi(x)\Bigr|\le q\qquad(\chi\in E) .
$$

Then $E$ is an interpolation set. More precisely, for every bounded function $\varphi\colon E\to\mathbb{C}$ there is a family $(c_x)_{x\in
G}$ with $\varphi(\chi)=\sum_{x\in G}c_x\chi(x)$ for all $\chi\in E$ and $\sum_{x\in G}|c_x|\le\frac B{1-q}\|\varphi\|_\infty$.
:::

:::{prf:proof}
We first extend the assumption to all functions $\varphi\colon E\to\mathbb{C}$ with $\|\varphi\|_\infty\le1$. Each value can be written as
$\varphi(\chi)=u(\chi)\cos\theta(\chi)$ with $|u(\chi)|=1$ and $0\le\theta(\chi)\le\frac\pi2$. Then $\varphi=\frac12(\varphi_++\varphi_-)$,
where $\varphi_\pm=ue^{\pm i\theta}$ have the absolute value $1$. The mean of two families for $\varphi_+$ and $\varphi_-$ is a family
$(c_x)$ with $\sum_x|c_x|\le B$ that approximates $\varphi$ with an error of at most $q$.

Now let $\varphi$ be bounded, and let $M=\|\varphi\|_\infty$. By induction we choose families $c^{(j)}$ with $j\geq0$ such that
$\sum_x|c^{(j)}_x|\le BMq^j$ and such that the functions

$$
\varphi_0=\varphi,\qquad\varphi_{j+1}(\chi)=\varphi_j(\chi)-\sum_{x\in G}c^{(j)}_x\chi(x)\qquad(\chi\in E)
$$

satisfy $\|\varphi_j\|_\infty\le Mq^j$, where $q^0=1$. If $Mq^j=0$, then $\varphi_j=0$, and we take $c^{(j)}=0$. Otherwise we apply the
first part to $\varphi_j/(Mq^j)$ and multiply the resulting family by $Mq^j$. Let $c_x=\sum_{j\geq0}c^{(j)}_x$. Then
$\sum_x|c_x|\le\sum_jBMq^j=\frac{BM}{1-q}$. For $\chi\in E$ the sum $\sum_xc_x\chi(x)$ is the limit of
$\sum_{i<j}\sum_xc^{(i)}_x\chi(x)=\varphi(\chi)-\varphi_j(\chi)$ for $j\to\infty$, and this limit is $\varphi(\chi)$.
:::

The assumption holds with $B=1$ if for every function $\varphi$ of absolute value $1$ on $E$ there are a point $x\in G$ and a number
$v\in\mathbb{S}$ with $|\varphi(\chi)-v\chi(x)|\le q$ for all $\chi\in E$.

:::{prf:proposition} Interpolation sets are Sidon sets
:label: prop-interpolation-sets-are-sidon

Let $G$ be a compact Hausdorff abelian group, and let $E\subseteq\widehat G$.

1. If $E$ is an interpolation set, then there is a number $B<\infty$ such that for every bounded function $\varphi\colon E\to\mathbb{C}$
   there is a family $(c_x)_{x\in G}$ with $\varphi(\chi)=\sum_{x\in G}c_x\chi(x)$ for all $\chi\in E$ and $\sum_{x\in G}|c_x|\le
   B\|\varphi\|_\infty$.
1. If $E$ is nonempty and $B$ is a number as in (1), then $C(E)\le B$. So every interpolation set is a Sidon set.
1. Subsets of interpolation sets are interpolation sets, and every finite set $E\subseteq\widehat G$ is an interpolation set.
:::

:::{prf:proof}
(1) Let $\ell^1(G)$ be the space of the families $c=(c_x)_{x\in G}$ with $\|c\|_1=\sum_x|c_x|<\infty$. It is the space $L^1$ of the counting
measure on the set $G$, and so a Banach space ({prf:ref}`thm-completeness-lebesgue-spaces`). The space $\ell^\infty(E)$ of the bounded
functions on $E$ is a Banach space as well, since uniform limits of bounded functions are bounded. The map
$T\colon\ell^1(G)\to\ell^\infty(E)$ with $(Tc)(\chi)=\sum_xc_x\chi(x)$ is linear with $\|Tc\|_\infty\le\|c\|_1$, and it is surjective by
assumption. By the open mapping theorem ({prf:ref}`thm-open-mapping`) there is $\delta>0$ such that every $\varphi$ with
$\|\varphi\|_\infty<\delta$ is $Tc$ with $\|c\|_1<1$. By homogeneity $B=\frac2\delta$ has the required property.

(2) Let $F\subseteq E$ be finite and nonempty, let $p=\sum_{\chi\in F}a_\chi\chi$, and let $\varphi\colon E\to\mathbb{C}$ be a function with
$|\varphi|=1$ and with $a_\chi\varphi(\chi)=|a_\chi|$ for $\chi\in F$. Let $c$ be a family for $\varphi$ as in (1). Then

$$
\sum_{\chi\in F}|a_\chi|=\sum_{\chi\in F}a_\chi\sum_{x\in G}c_x\chi(x)=\sum_{x\in G}c_x\,p(x)\le B\,\|p\|_\infty ,
$$

and so $C(F)\le B$. For $E=\varnothing$ we have $C(E)=1$.

(3) A bounded function on a subset of $E$ can be extended to $E$ by $0$. Let $E$ be finite and nonempty. The vectors $(\chi(x))_{\chi\in E}$
with $x\in G$ span the space $\mathbb{C}^E$, because otherwise there would be a family $(a_\chi)_{\chi\in E}\neq0$ with $\sum_{\chi\in
E}a_\chi\chi(x)=0$ for all $x\in G$, against the linear independence of distinct characters
({prf:ref}`lem-orthogonality-of-characters-compact`(3)). So every function on $E$ has the form in {prf:ref}`def-interpolation-set` with a
family $(c_x)$ in which only finitely many members differ from $0$.
:::

The converse of (2) fails, as {prf:ref}`ex-sidon-set-not-interpolation-set` below shows.

(sec-proportional-independence)=
## Independent subsets of proportional weight

:::{prf:definition} Proportional independence
:label: def-proportional-independence

Let $\Gamma$ be an abelian group, let $H\geq1$ be an integer, and let $0\le\alpha\le1$.

1. A set $S\subseteq\Gamma$ has the property $\mathrm{PP}_H(\alpha)$ if for every finite set $F\subseteq S$ and every function $w\colon
   F\to[0,\infty)$ there is an $H$-independent set $F'\subseteq F$ with

   $$
     \sum_{s\in F'}w(s)\geq\alpha\sum_{s\in F}w(s) .
   $$
1. A family $(s_i)_{i\in I}$ of elements of $\Gamma$ is $H$-independent if $b=0$ is the only family $b=(b_i)_{i\in I}$ of integers with
   $|b_i|\le H$ for all $i$, with $b_i=0$ for all but finitely many $i$, and with $\sum_{i\in I}b_is_i=0$. The family has the property
   $\mathrm{PP}_H(\alpha)$ if for every finite set $J\subseteq I$ and every function $w\colon J\to[0,\infty)$ there is a set $J'\subseteq J$
   such that the family $(s_i)_{i\in J'}$ is $H$-independent and $\sum_{i\in J'}w(i)\geq\alpha\sum_{i\in J}w(i)$.
:::

The members of an $H$-independent family are distinct, since $s_i=s_j$ gives the relation $s_i-s_j=0$. So a set $S$ is $H$-independent, or
has the property $\mathrm{PP}_H(\alpha)$, if and only if the family $(s)_{s\in S}$ of its elements has the same property. This page is about
sets.

The numbers $w(s)$ are called weights. For the constant weight $1$ the condition says that every finite set $F\subseteq S$ has an
$H$-independent subset with at least $\alpha|F|$ elements.

:::{prf:proposition} Properties of proportional independence
:label: prop-proportional-independence-properties

Let $\Gamma$ be an abelian group, let $S\subseteq\Gamma$, let $H\geq1$ be an integer, and let $0\le\alpha\le1$.

1. If $S$ has the property $\mathrm{PP}_H(\alpha)$, then every subset of $S$ has the property $\mathrm{PP}_{H'}(\alpha')$ for all integers
   $1\le H'\le H$ and all $0\le\alpha'\le\alpha$.
1. The set $S$ has the property $\mathrm{PP}_H(1)$ if and only if it is $H$-independent. If $S$ has the property $\mathrm{PP}_H(\alpha)$
   with $\alpha>0$, then the order of every element of $S$ is infinite or greater than $H$. In particular $0\notin S$.
1. Let $\varphi\colon\Gamma\to\Gamma'$ be a homomorphism of abelian groups that is injective on the subgroup generated by $S$. Then
   $\varphi(S)$ has the property $\mathrm{PP}_H(\alpha)$ if and only if $S$ has it.
1. Let $\sigma\colon S\to\{-1,1\}$ be a function such that $s\mapsto\sigma(s)s$ is injective on $S$. Then the set $\{\sigma(s)s:s\in S\}$
   has the property $\mathrm{PP}_H(\alpha)$ if and only if $S$ has it.
1. Let $S_1,S_2\subseteq\Gamma$ have the properties $\mathrm{PP}_H(\alpha_1)$ and $\mathrm{PP}_H(\alpha_2)$ with $0<\alpha_1,\alpha_2\le1$.
   Then $S_1\cup S_2$ has the property $\mathrm{PP}_H(\alpha)$ with $\alpha=\alpha_1\alpha_2/(\alpha_1+\alpha_2)$.
:::

:::{prf:proof}
(1) This follows from the definition, since an $H$-independent set is $H'$-independent ({prf:ref}`prop-height-independent-sets`(2)).

(2) If $S$ is $H$-independent, then so is every finite $F\subseteq S$, and we take $F'=F$. Conversely, let $S$ have the property
$\mathrm{PP}_H(1)$. For a finite set $F\subseteq S$ and the constant weight $1$ the set $F'\subseteq F$ has at least $|F|$ elements. So
$F'=F$, and $F$ is $H$-independent. A relation between elements of $S$ involves only finitely many of them, so $S$ is $H$-independent. For
the second claim let $F=\{s\}$ and $w(s)=1$. Then $F'=\{s\}$, and {prf:ref}`prop-height-independent-sets`(2) gives the claim.

(3) This follows from {prf:ref}`prop-height-independent-sets`(4), applied to the finite subsets of $S$, on which $\varphi$ is injective.

(4) A relation $\sum_sb_s\sigma(s)s=0$ with $|b_s|\le H$ is the relation with the coefficients $b_s\sigma(s)$ between the elements $s$. So a
subset $F'$ of $S$ is $H$-independent if and only if its image is.

(5) Let $F\subseteq S_1\cup S_2$ be finite, let $w\colon F\to[0,\infty)$, and let $F_1=F\cap S_1$ and $F_2=F\setminus S_1$, so that
$F_2\subseteq S_2$. For $i=1,2$ there is an $H$-independent set $F_i'\subseteq F_i$ with $w(F_i')\geq\alpha_iw(F_i)$. If both numbers
$\alpha_iw(F_i)$ were smaller than $\alpha w(F)$, then

$$
w(F)=w(F_1)+w(F_2)<\alpha w(F)\Bigl(\frac1{\alpha_1}+\frac1{\alpha_2}\Bigr)=w(F),
$$

a contradiction. So $F'=F_1'$ or $F'=F_2'$ has the required weight.
:::

Proportional independence gives lower bounds for the two constants. If almost all of the weight can be carried by sets of a large height of
independence, then both constants are close to $1$.

:::{prf:lemma} Real-part constant and proportional independence
:label: lem-proportional-independence-sidon-constant

Let $G$ be a compact Hausdorff abelian group, let $H\geq1$ be an integer, let $0\le\varepsilon\le1$, and let $E\subseteq\widehat G$ have the
property $\mathrm{PP}_H(1-\varepsilon)$. Then

$$
c(E)\geq\Bigl(1-\frac1H\Bigr)(1-\varepsilon)-\varepsilon .
$$

In particular, if $E$ is $H$-independent, then $c(E)\geq1-\frac1H$, and if moreover $H\geq2$, then $C(E)\le\frac H{H-1}$.
:::

:::{prf:proof}
Let $F\subseteq E$ be finite and nonempty, let $\sum_{\chi\in F}|a_\chi|=1$, and let $p=\sum_{\chi\in F}a_\chi\chi$. For the weights
$w(\chi)=|a_\chi|$ there is an $H$-independent set $F'\subseteq F$ with $\beta=\sum_{\chi\in F'}|a_\chi|\geq1-\varepsilon$. For $\chi\in F'$
let $w_\chi\in\mathbb{S}$ with $a_\chi\overline{w_\chi}=|a_\chi|$, and let $R$ be the Riesz product of {prf:ref}`prop-riesz-product`(5) for
the set $F'$ and these numbers. With the normalised Haar measure $m$ of $G$ we have $R\geq0$, $\int R\,dm=1$, and $\int
R\chi\,dm=(1-\frac1H)\overline{w_\chi}$ for $\chi\in F'$. For $\chi\in F\setminus F'$ we use $|\int R\chi\,dm|\le1$. So

$$
\begin{aligned}
\max_{x\in G}\operatorname{Re}p(x)&\geq\int R\operatorname{Re}p\,dm=\operatorname{Re}\sum_{\chi\in F}a_\chi\int R\chi\,dm\\
&\geq\Bigl(1-\frac1H\Bigr)\beta-(1-\beta)\geq\Bigl(1-\frac1H\Bigr)(1-\varepsilon)-\varepsilon .
\end{aligned}
$$

This proves the first claim for $E\neq\varnothing$, and $c(\varnothing)=1$. An $H$-independent set has the property $\mathrm{PP}_H(1)$
({prf:ref}`prop-proportional-independence-properties`(2)), and $C(E)\le1/c(E)$ if $c(E)>0$ ({prf:ref}`prop-sidon-constant-elementary`(1)).
:::

:::{prf:example} Powers of an integer
:label: ex-powers-sidon-constant

Let $a\geq3$ be an integer, and let $E=\{a^j:j\geq0\}\subseteq\mathbb{Z}$. Then

$$
c(E)\geq\frac{a-2}{a-1}\qquad\text{and}\qquad C(E)\le\frac{a-1}{a-2} .
$$

For $a=3$ this says that $\sum_j|b_j|\le2\max_t|\sum_jb_je(3^jt)|$ for all finite sums with complex numbers $b_j$. The set $\{2^j:j\geq0\}$
satisfies $c\geq\frac18$ and $C\le3\sqrt3$.
:::

:::{prf:proof}
The set $E$ is $(a-1)$-independent by {prf:ref}`prop-height-independent-sets`(5), and
{prf:ref}`lem-proportional-independence-sidon-constant` applies with $H=a-1$. The powers of $2$ form a quasi-independent set for the same
reason, and we use {prf:ref}`prop-dissociated-sets-are-sidon`.
:::

For $H=1$ the lower bound in {prf:ref}`lem-proportional-independence-sidon-constant` is not positive. However, quasi-independent subsets of
proportional weight are enough for the Sidon property.

:::{prf:proposition} Weighted quasi-independence implies the Sidon property
:label: prop-weighted-quasi-independence-sidon

Let $G$ be a compact Hausdorff abelian group, let $0<\delta\le1$, and let $E\subseteq\widehat G$ have the property $\mathrm{PP}_1(\delta)$.
Then $E$ is a Sidon set, and

$$
C(E)\le3\sqrt{6-3\delta}\;\delta^{-3/2} .
$$
:::

:::{prf:proof}
Let $F\subseteq E$ be finite and nonempty, let $\sum_{\chi\in F}|a_\chi|=1$, and let $p=\sum_{\chi\in F}a_\chi\chi$. For the weights
$|a_\chi|$ there is a quasi-independent set $A\subseteq F$ with $\beta=\sum_{\chi\in A}|a_\chi|\geq\delta$. For $\chi\in A$ choose
$w_\chi\in\mathbb{S}$ with $a_\chi\overline{w_\chi}=|a_\chi|$, let $0\le s\le1$, and let $g$ be the polynomial of
{prf:ref}`lem-quasi-independent-test-polynomial`. With the normalised Haar measure $m$ of $G$ we obtain

$$
\begin{aligned}
\|p\|_\infty&\geq\Bigl|\int gp\,dm\Bigr|=\Bigl|\sum_{\chi\in F}a_\chi\int g\chi\,dm\Bigr|\geq\Bigl(\frac s2-\frac{s^3}2\Bigr)\beta-s^3(1-\beta)\\
&=\Bigl(\frac s2+\frac{s^3}2\Bigr)\beta-s^3\geq\frac{s\delta}2-s^3\Bigl(1-\frac\delta2\Bigr) .
\end{aligned}
$$

Let $s=\sqrt{\delta/(6-3\delta)}$, which is at most $1/\sqrt3$, since $\delta\le1$. Then $s^2(1-\frac\delta2)=\frac\delta6$, and the right
side is $s(\frac\delta2-\frac\delta6)=\frac{s\delta}3=\delta^{3/2}/(3\sqrt{6-3\delta})$. This proves the bound for $C(F)$ for every nonempty
finite $F\subseteq E$. If $E=\varnothing$, then $C(E)=1$, and the bound is at least $3\sqrt3$.
:::

For $\delta=1$ this is the bound $3\sqrt3$ of {prf:ref}`prop-dissociated-sets-are-sidon`(1).

:::{prf:example} A Sidon set that is not an interpolation set
:label: ex-sidon-set-not-interpolation-set

Let $E_1=\{3^k:k\geq1\}$ and $E_2=\{3^k+k:k\geq1\}$. The set $E=E_1\cup E_2$ of integers is a Sidon set with $C(E)\le18$, and it is not an
interpolation set.
:::

:::{prf:proof}
The set $E_1$ is quasi-independent by {prf:ref}`prop-height-independent-sets`(5) and (2). Let $b_k=3^k+k$. For $k\geq1$ we have

$$
\sum_{i<k}b_i=\frac{3^k-3}2+\frac{k(k-1)}2<3^k+k=b_k ,
$$

since $k(k-1)\le3^k$. In a sum $\sum_{i\le k}\varepsilon_ib_i$ with $\varepsilon_i\in\{-1,0,1\}$ and $\varepsilon_k\neq0$ the last term is
therefore larger in absolute value than the sum of the others, so that the sum is not $0$. So $E_2$ is quasi-independent. By
{prf:ref}`prop-proportional-independence-properties`(2) and (5) $E$ has the property $\mathrm{PP}_1(\frac12)$, and
{prf:ref}`prop-weighted-quasi-independence-sidon` gives $C(E)\le3\sqrt{9/2}\cdot2^{3/2}=18$.

We have $3^k<3^k+k<3^{k+1}$ for $k\geq1$, so $E_1$ and $E_2$ are disjoint. Let $\varphi\colon E\to\mathbb{C}$ be $0$ on $E_1$ and $1$ on
$E_2$. Suppose that $\varphi(n)=\sum_{t\in\mathbb{T}}c_te(nt)$ for $n\in E$ with $M=\sum_t|c_t|<\infty$. For every $k\geq1$

$$
1=|\varphi(3^k+k)-\varphi(3^k)|=\Bigl|\sum_{t\in\mathbb{T}}c_te(3^kt)\bigl(e(kt)-1\bigr)\Bigr|\le\sum_{t\in\mathbb{T}}|c_t|\,|e(kt)-1| .
$$

Let $T\subseteq\mathbb{T}$ be a nonempty finite set with $\sum_{t\notin T}|c_t|\le\frac18$. By simultaneous approximation
({prf:ref}`cor-simultaneous-approximation`) there is an integer $k\geq1$ such that for every $t\in T$ the class $kt$ contains a real number
of absolute value less than $\frac1{2\pi(4M+1)}$. Then $|e(kt)-1|\le\frac1{4M+1}$ for all $t\in T$. For this $k$ the right side is at most
$\frac M{4M+1}+\frac28<1$, a contradiction.
:::

(sec-sidon-exponential-moments)=
## Exponential moments and arithmetic progressions

A sum of characters from a Sidon set behaves in some respects like a sum with random signs. The next lemma makes this precise for the
exponential moments.

:::{prf:lemma} Exponential moments of Sidon polynomials
:label: lem-sidon-exponential-moment

Let $G$ be a compact Hausdorff abelian group with normalised Haar measure $m$, let $C\geq1$, and let $F\subseteq\widehat G$ be a nonempty
finite set with $C(F)\le C$. Let $a_\chi\in\mathbb{C}$ for $\chi\in F$, and let $P=\sum_{\chi\in F}a_\chi\chi$. For every $\lambda\geq0$

$$
\int_G\exp(\lambda|P|)\,dm\le4\exp\Bigl(C^2\lambda^2\sum_{\chi\in F}|a_\chi|^2\Bigr) .
$$
:::

:::{prf:proof}
Let $\Sigma=\{-1,1\}^F$. For $\sigma\in\Sigma$ let $P_\sigma=\sum_{\chi\in F}\sigma_\chi a_\chi\chi$. By
{prf:ref}`prop-sidon-constant-elementary`(3) the set $F^{-1}=\{\overline\chi:\chi\in F\}$ satisfies $C(F^{-1})\le C$. So
{prf:ref}`thm-sidon-interpolation`(1), applied to the function $\overline\chi\mapsto\sigma_\chi$ on $F^{-1}$, gives a regular complex Borel
measure $\mu_\sigma$ on $G$ with

$$
\int_G\chi\,d\mu_\sigma=\widehat{\mu_\sigma}(\overline\chi)=\sigma_\chi\quad(\chi\in F)\qquad\text{and}\qquad\kappa_\sigma=\|\mu_\sigma\|\le C .
$$

We have $\kappa_\sigma\geq|\sigma_\chi|=1$ ({prf:ref}`prop-fourier-coefficients-properties`(1)). For $x\in G$

$$
\int_GP_\sigma(x+u)\,d\mu_\sigma(u)=\sum_{\chi\in F}\sigma_\chi a_\chi\chi(x)\int_G\chi\,d\mu_\sigma=\sum_{\chi\in F}\sigma_\chi^2a_\chi\chi(x)=P(x) .
$$

Hence $|P(x)|\le\int f_x\,d\rho$ with the probability measure $\rho=|\mu_\sigma|/\kappa_\sigma$ and the function $f_x(u)=C|P_\sigma(x+u)|$.
We use the inequality $e^y\geq e^b(1+y-b)$, which holds for all real $y$ and $b$ because $e^{y-b}\geq1+(y-b)$. With $y=\lambda f_x(u)$ and
$b=\lambda\int f_x\,d\rho$ it gives after integration with respect to $\rho$

$$
\exp(\lambda|P(x)|)\le e^b\le\int_G\exp\bigl(\lambda C|P_\sigma(x+u)|\bigr)\,d\rho(u) .
$$

The function $(x,u)\mapsto P_\sigma(x+u)=\sum_\chi\sigma_\chi a_\chi\chi(x)\chi(u)$ is measurable for the product of the Borel
$\sigma$-algebras. We integrate over $x$, exchange the integrals by Tonelli's theorem ({prf:ref}`thm-tonelli`), and use that $m$ is
invariant under translations. The result is

$$
\int_G\exp(\lambda|P|)\,dm\le\int_G\exp(\lambda C|P_\sigma|)\,dm\qquad(\sigma\in\Sigma) .
$$

So the left side is at most the average over $\sigma\in\Sigma$ of the right side. For $z\in\mathbb{C}$ we have
$|z|\le\sqrt2\max(|\operatorname{Re}z|,|\operatorname{Im}z|)$, and so, with $\lambda'=\sqrt2\lambda C$,

$$
\exp(\lambda C|z|)\le2\cosh(\lambda'\operatorname{Re}z)+2\cosh(\lambda'\operatorname{Im}z) .
$$

Let $x\in G$, and let $r_\chi=\operatorname{Re}(a_\chi\chi(x))$ for $\chi\in F$, so that $\operatorname{Re}P_\sigma(x)=\sum_\chi\sigma_\chi
r_\chi$. The average of the numbers $\exp(\lambda'\sum_\chi\sigma_\chi r_\chi)$ over $\sigma\in\Sigma$ is $\prod_\chi\cosh(\lambda'r_\chi)$,
and it does not change if $\lambda'$ is replaced by $-\lambda'$. We compare the power series of $\cosh y$ and $\exp(y^2/2)$, using
$(2j)!\geq2^jj!$, and obtain $\cosh y\le\exp(y^2/2)$. So

$$
\begin{aligned}
\frac1{|\Sigma|}\sum_{\sigma\in\Sigma}\cosh(\lambda'\operatorname{Re}P_\sigma(x))&=\prod_{\chi\in F}\cosh(\lambda'r_\chi)
\le\exp\Bigl(C^2\lambda^2\sum_{\chi\in F}r_\chi^2\Bigr)\\
&\le\exp\Bigl(C^2\lambda^2\sum_{\chi\in F}|a_\chi|^2\Bigr) .
\end{aligned}
$$

The same bound holds for the imaginary parts. The sum of the two contributions, each with the factor $2$, gives the claim.
:::

:::{prf:corollary} Sidon sets in arithmetic progressions
:label: cor-sidon-sets-in-progressions

Let $E\subseteq\mathbb{Z}$ be a Sidon set, and let $r$, $q\geq1$, and $N\geq1$ be integers. Then

$$
\bigl|E\cap\{r+q,r+2q,\dots,r+Nq\}\bigr|\le16\,C(E)^2\log(12N) .
$$
:::

:::{prf:proof}
Let $C=C(E)$, and let $F$ be the set of the integers $n$ with $1\le n\le N$ and $r+qn\in E$. We may assume that $F\neq\varnothing$. By
{prf:ref}`prop-sidon-constant-elementary`(2) and (4) $C(F)=C(\{r+qn:n\in F\})\le C$. Let $P(t)=\sum_{n\in F}e(nt)$. If $t$ is the class of a
real number $x$ with $|x|\le\frac1{6N}$, then $|nx|\le\frac16$ for $n\in F$, so $\operatorname{Re}e(nt)\geq\frac12$ and
$|P(t)|\geq\frac12|F|$. The set of these $t$ has the Haar measure $\frac1{3N}$. {prf:ref}`lem-sidon-exponential-moment` with
$\lambda=\frac1{4C^2}$ gives

$$
\frac1{3N}\exp\Bigl(\frac{|F|}{8C^2}\Bigr)\le\int_{\mathbb{T}}\exp(\lambda|P|)\,dm\le4\exp\Bigl(\frac{|F|}{16C^2}\Bigr) .
$$

So $\frac{|F|}{16C^2}\le\log(12N)$.
:::

:::{prf:example} Additive Sidon sets
:label: ex-additive-sidon-sets

A set $A$ of integers is called a $B_2$ *set*, or a Sidon set in the additive sense, if $a+b=c+d$ with $a,b,c,d\in A$ implies that
$\{a,b\}=\{c,d\}$.

1. The set $\{1,2\}\cup\{3^j:j\geq1\}$ is a Sidon set in the sense of {prf:ref}`def-sidon-set-harmonic-analysis`. It is not a $B_2$ set,
   because $1+3=2+2$.
1. There is a $B_2$ set $A$ of positive integers that has at least $N^{1/4}-1$ elements in $\{1,\dots,N\}$ for every $N\geq1$. It is not a
   Sidon set in the sense of {prf:ref}`def-sidon-set-harmonic-analysis`.
:::

:::{prf:proof}
(1) The powers of $3$ form a Sidon set by {prf:ref}`ex-powers-sidon-constant`, and we add one element
({prf:ref}`prop-sidon-constant-elementary`(3)).

(2) Let $a_1=1$. Suppose that $A_k=\{a_1<\dots<a_k\}$ is a $B_2$ set. Let $x>a_k$ be an integer such that $A_k\cup\{x\}$ is not a $B_2$ set,
and consider an equation $a+b=c+d$ with $\{a,b\}\neq\{c,d\}$ that shows this. No term on the left is equal to a term on the right, because
otherwise the remaining two terms would be equal as well. Since $A_k$ is a $B_2$ set, $x$ is one of the terms, and it stands on one side
only, say on the left. If it stood there twice, the left side $2x$ would be larger than the right side. So $x=c+d-b$ with $b,c,d\in A_k$.
There are at most $k^3$ integers of this form, so one of the $k^3+1$ integers after $a_k$, which we call $a_{k+1}$, has the property that
$A_{k+1}=A_k\cup\{a_{k+1}\}$ is a $B_2$ set. Then $a_{k+1}\le a_k+k^3+1$, and by induction $a_k\le k^4$ for all $k\geq1$, since
$k^4+k^3+1\le(k+1)^4$. The union $A$ of the sets $A_k$ is a $B_2$ set, because every equation involves only finitely many elements. If
$k\geq1$ is an integer with $k\le N^{1/4}$, then $a_1,\dots,a_k\le N$. So $A$ has at least $N^{1/4}-1$ elements in $\{1,\dots,N\}$. If $A$
were a Sidon set, then $N^{1/4}-1\le16\,C(A)^2\log(12N)$ for all $N\geq1$ by {prf:ref}`cor-sidon-sets-in-progressions`, which is false for
large $N$.
:::

(sec-weighted-independent-extraction)=
## Extraction of independent subsets

Let $E$ be a Sidon set that lies in a torsion-free group and does not contain the neutral element. We show that $E$ has the property
$\mathrm{PP}_H(\gamma)$ for every $H$, with $\gamma>0$ that depends only on $H$ and on the Sidon constant. For the constant weight $1$ this
uses the exponential moments. The passage to arbitrary weights is a combinatorial argument that works in every abelian group. We begin with
this part.

:::{prf:lemma} From equal weights to arbitrary weights
:label: lem-independent-extraction-from-levels

Let $\Gamma$ be an abelian group, let $S\subseteq\Gamma$, let $H\geq1$ be an integer, and let $0<\theta\le1$. Suppose that every finite set
$F\subseteq S$ has a $2H$-independent subset with at least $\theta|F|$ elements. Then $S$ has the property
$\mathrm{PP}_H(\theta/(2^{17}H))$.
:::

:::{prf:proof}
Let $F\subseteq S$ be finite, and let $w\colon F\to[0,\infty)$. If $w(F)=0$, then $F'=\varnothing$ has the required property. Otherwise we
may omit the elements of weight $0$ and multiply $w$ by a positive number, so that $0<w(s)\le1$ for all $s\in F$. Let $R=2^{10}H$.

*Selection of levels.* For $a\geq0$ let $F_a=\{s\in F:2^{-a-1}<w(s)\le2^{-a}\}$. For every $a$ with $F_a\neq\varnothing$ let $Q_a\subseteq
F_a$ be a $2H$-independent set with $|Q_a|\geq\theta|F_a|$. It is not empty. We have

$$
w(Q_a)\geq2^{-a-1}|Q_a|\geq\theta2^{-a-1}|F_a|\geq\tfrac\theta2w(F_a),
$$

so the sum of the numbers $w(Q_a)$ is at least $\frac\theta2w(F)$. For $i\geq0$ let $I_i$ be the set of all $a$ with $F_a\neq\varnothing$
and $R^i\le|Q_a|<R^{i+1}$. If $I_i\neq\varnothing$, let $a_i$ be its least element. Then $w(Q_{a_i})\geq2^{-a_i-1}R^i$, and

$$
\sum_{a\in I_i}w(Q_a)\le\sum_{a\geq a_i}2^{-a}R^{i+1}=2^{1-a_i}R^{i+1}\le4R\,w(Q_{a_i}) .
$$

So the sum of the numbers $w(Q_{a_i})$ over all $i$ with $I_i\neq\varnothing$ is at least $\frac\theta{8R}w(F)$. We keep either the sets
$Q_{a_i}$ with even $i$ or those with odd $i$, whichever have the larger total weight. We list the sets that we keep by increasing size as
$A_1,\dots,A_l$ and write $m_j=|A_j|$. These sets are pairwise disjoint and $2H$-independent, each of them is contained in one of the levels
$F_a$, and

$$
\sum_{j=1}^lw(A_j)\geq\frac\theta{16R}w(F),\qquad m_{j+1}\geq R\,m_j\quad(1\le j<l) .
$$ (eq-extraction-kept-weight)

The second claim holds because the indices $i$ of two of the sets differ by at least $2$.

*Bad vectors.* Fix $j$ and let $n=m_j$. For $b\in\mathbb{Z}^{A_j}$ let $\operatorname{supp}b=\{s:b_s\neq0\}$. We call $b$ *bad* if $b\neq0$,
if $|b_s|\le H$ for all $s$, and if there are vectors $u^{(i)}\in\mathbb{Z}^{A_i}$ for $i\neq j$ such that, with $d=|\operatorname{supp}b|$,

$$
\sum_{s\in A_j}b_ss=\sum_{i\neq j}\sum_{s\in A_i}u^{(i)}_ss\qquad\text{and}\qquad
\sum_{s\in A_i}|u^{(i)}_s|\le Hd\Bigl(\frac{m_j}{m_i}\Bigr)^2\quad(i\neq j) .
$$

We claim that there are at most $2^{n/16}$ bad vectors. Since $A_j$ is $2H$-independent, the elements $\sum_sb_ss$ are distinct for distinct
vectors $b$ with $|b_s|\le H$ ({prf:ref}`prop-height-independent-sets`(3)). Moreover $d\le n$. So the number of bad vectors is at most the
product over $i\neq j$ of the numbers $K_i$ of vectors $u\in\mathbb{Z}^{A_i}$ with $\sum_s|u_s|\le Hn(n/m_i)^2$. We use the inequality

$$
\binom{u+v}u\le\frac{(u+v)^u}{u!}\le\Bigl(3\Bigl(1+\frac vu\Bigr)\Bigr)^u
$$ (eq-extraction-binomial)

for integers $u\geq1$ and $v\geq0$, which follows from $u^u/u!\le\exp(u)\le3^u$.

Let $i<j$, and let $r=n/m_i\geq R^{j-i}$. The number of vectors of $m_i$ nonnegative integers whose sum is at most $T$ is
$\binom{m_i+T}{m_i}$, and each of them arises from at most $2^{m_i}$ vectors $u$. For $T=\lfloor Hnr^2\rfloor$ we have $T/m_i\le Hr^3$, and
{eq}`eq-extraction-binomial` gives

$$
\log K_i\le\frac nr\log\bigl(6(1+Hr^3)\bigr)\le\frac{4n\log r}r .
$$

Here we used that $r\geq R\geq2^{10}H$, so that $1+Hr^3\le2\cdot2^{-10}r^4$ and $6(1+Hr^3)\le r^4$.

Let $i>j$, and let $r=m_i/n\geq R^{i-j}$. If $T=\lfloor Hn/r^2\rfloor$ is $0$, then $K_i=1$. Otherwise each vector $u\in\mathbb{Z}^{A_i}$
with $\sum_s|u_s|\le T$ is the sum of $T$ vectors, each of which is $0$ or a unit vector or the negative of a unit vector. There are
$2m_i+1$ such vectors, so $K_i\le\binom{2m_i+T}T\le(3(1+2m_i/T))^T$ by {eq}`eq-extraction-binomial`. For $v>0$ the function $y\mapsto
y\log(3(1+v/y))$ is increasing on $(0,\infty)$, because with $z=v/y$ its derivative is $\log3+\log(1+z)-\frac z{1+z}>0$. So we may replace
$T$ by $Hn/r^2$, and obtain

$$
\log K_i\le\frac{Hn}{r^2}\log\Bigl(3\Bigl(1+\frac{2r^3}H\Bigr)\Bigr)\le\frac{4n\log r}{2^{10}r},
$$

since $H/r\le2^{-10}$ and $3(1+2r^3)\le r^4$ for $r\geq2^{10}$.

The function $r\mapsto\frac{\log r}r$ is decreasing for $r\geq3$. We add the two estimates over all $i$, with $r\geq R^k$ for
$k=|i-j|\geq1$, and use $\sum_{k\geq1}kR^{-k}=R/(R-1)^2$. So the logarithm of the number of bad vectors is at most

$$
\begin{aligned}
5n\sum_{k\geq1}\frac{k\log R}{R^k}&=5n\log R\,\frac R{(R-1)^2}=5n\,\frac{\log R}R\Bigl(\frac R{R-1}\Bigr)^2\\
&\le5n\cdot\frac{10\log2}{1024}\cdot1.01<\frac{n\log2}{16} .
\end{aligned}
$$

*Removal of the bad vectors.* We claim that $A_j$ has a subset $B_j$ with $w(B_j)\geq\frac18w(A_j)$ that contains the support of no bad
vector. Let first $n<8$. For $i<j$ we have $1\le m_i\le n/R<1$, which is impossible, so $j=1$. For $i>j$ we have $Hn(n/m_i)^2\le7H/R^2<1$.
So a bad vector $b$ would satisfy $\sum_sb_ss=0$, against the independence of $A_j$. There are no bad vectors, and we take $B_j=A_j$.

Let $n\geq8$, and let $Y$ be a random subset of $A_j$ that contains each element with probability $\frac12$, independently of the others.
The sets $Y$ and $A_j\setminus Y$ have the same distribution, so $|Y|\geq\frac n2$ with probability at least $\frac12$. The expected number
of bad vectors $b$ with $|\operatorname{supp}b|\geq\frac n4$ and $\operatorname{supp}b\subseteq Y$ is at most
$2^{n/16}2^{-n/4}=2^{-3n/16}\le2^{-3/2}<\frac12$. So there is a set $Y\subseteq A_j$ with $|Y|\geq\frac n2$ that contains the support of no
bad vector $b$ with $|\operatorname{supp}b|\geq\frac n4$. Among the families of bad vectors with pairwise disjoint supports contained in $Y$
we choose a maximal one, $b^{(1)},\dots,b^{(h)}$, and let $D$ be the union of the supports. If $h\geq1$, then $b=b^{(1)}+\dots+b^{(h)}$ is
bad as well. Indeed its entries are at most $H$ in absolute value because the supports are disjoint, and the sums of the corresponding
vectors $u^{(i)}$ satisfy the required bounds because $|\operatorname{supp}b|$ is the sum of the numbers $|\operatorname{supp}b^{(k)}|$. So
$|D|=|\operatorname{supp}b|<\frac n4$. Let $B_j=Y\setminus D$. It has at least $\frac n4$ elements, and by the maximality of the family it
contains the support of no bad vector. All weights on $A_j$ lie in an interval $(2^{-a-1},2^{-a}]$, and so $w(B_j)\geq2^{-a-1}\frac
n4\geq\frac18w(A_j)$.

*Conclusion.* Let $F'=B_1\cup\dots\cup B_l$. By {eq}`eq-extraction-kept-weight` $w(F')\geq\frac\theta{128R}w(F)=\frac\theta{2^{17}H}w(F)$.
Suppose that $F'$ is not $H$-independent. Then there are vectors $b^{(j)}\in\mathbb{Z}^{A_j}$, not all $0$, with
$\operatorname{supp}b^{(j)}\subseteq B_j$, with entries of absolute value at most $H$, and with $\sum_j\sum_sb^{(j)}_ss=0$. Let
$d_j=|\operatorname{supp}b^{(j)}|$, and choose $j$ such that $m_j^2d_j$ is as large as possible. Then $d_j>0$, and for $i\neq j$

$$
\sum_{s\in A_i}|b^{(i)}_s|\le Hd_i\le Hd_j\Bigl(\frac{m_j}{m_i}\Bigr)^2 .
$$

So $b^{(j)}$ is a bad vector, with $u^{(i)}=-b^{(i)}$ for $i\neq j$, and its support is contained in $B_j$, a contradiction.
:::

:::{prf:theorem} Extraction of independent subsets from Sidon sets
:label: thm-weighted-independent-extraction

Let $G$ be a compact Hausdorff abelian group whose group of characters $\widehat G$ is torsion-free, for example $G=\mathbb{T}$ with
$\widehat G=\mathbb{Z}$. Let $C\geq1$, and let $E\subseteq\widehat G$ be a set with $1\notin E$ and $C(E)\le C$.

1. (Equal weights) For every integer $L\geq1$ every finite set $F\subseteq E$ has an $L$-independent subset with at least
   $10^{-5}C^{-2}L^{-2}|F|$ elements.
1. (Arbitrary weights) For every integer $H\geq1$ the set $E$ has the property $\mathrm{PP}_H(\gamma)$ with

   $$
     \gamma=\gamma(C,H)=10^{-11}C^{-2}H^{-3} .
   $$

   In other words, for every finite set $F\subseteq E$ and every function $w\colon F\to[0,\infty)$ there is an $H$-independent set
   $F'\subseteq F$ with $\sum_{\chi\in F'}w(\chi)\geq\gamma\sum_{\chi\in F}w(\chi)$.
:::

:::{prf:proof}
(1) Let $F\subseteq E$ be finite and nonempty, and let $N=|F|$. By {prf:ref}`prop-sidon-constant-elementary`(2) $C(F)\le C$. Let

$$
p=\frac{\log2}{256\,C^2L^2},
$$

so that $\frac p{256}>10^{-5}C^{-2}L^{-2}$ and $p\le\frac1{2L}$. If $pN<256$, we take a set with one element $\chi\in F$. It is
$L$-independent, because $\chi\neq1$ has infinite order, and $1>\frac p{256}N$. From now on let $pN\geq256$.

*The number of relations in a random subset.* A *relation* on a set $X\subseteq F$ is a family $b=(b_\chi)_{\chi\in F}$ of integers with
$|b_\chi|\le L$ for all $\chi$, with $\prod_\chi\chi^{b_\chi}=1$, and with $\operatorname{supp}b=\{\chi:b_\chi\neq0\}\subseteq X$. The
family $b=0$ is a relation. Let $X$ be a random subset of $F$ that contains each element with probability $p$, independently of the others,
and let $Z(X)$ be the number of the relations on $X$. A set $T\subseteq F$ is contained in $X$ with probability $p^{|T|}$. So the
expectation of $Z(X)$ is the sum of $p^{|\operatorname{supp}b|}$ over all relations $b$ on $F$, and by {prf:ref}`prop-riesz-product`(1),
with $D=L$,

$$
\mathbb{E}(Z(X))=\int_G\prod_{\chi\in F}\Bigl(1+p\sum_{1\le|j|\le L}\chi^j\Bigr)\,dm=\int_G\prod_{\chi\in F}\Bigl(1+2p\sum_{j=1}^L\operatorname{Re}\chi^j\Bigr)\,dm ,
$$

where $m$ is the normalised Haar measure of $G$. The factors are nonnegative, since $2pL\le1$. Let $P=\sum_{\chi\in F}\chi$. Then
$\sum_{\chi\in F}\chi(x)^j=P(jx)$ for $x\in G$. By $1+y\le e^y$ and the convexity of the exponential function ({prf:ref}`thm-jensen`)

$$
\begin{aligned}
\mathbb{E}(Z(X))&\le\int_G\exp\Bigl(\frac1L\sum_{j=1}^L2pL\operatorname{Re}P(jx)\Bigr)\,dm(x)\\
&\le\frac1L\sum_{j=1}^L\int_G\exp\bigl(2pL|P(jx)|\bigr)\,dm(x) .
\end{aligned}
$$

For every $j\geq1$ and every continuous function $f$ on $G$ we have $\int f(jx)\,dm(x)=\int f\,dm$. For a character $f=\chi\neq1$ this holds
because $\chi(jx)=\chi^j(x)$ and $\chi^j\neq1$, so that both sides are $0$ ({prf:ref}`lem-orthogonality-of-characters-compact`(1)). So it
holds for all trigonometric polynomials, and for all continuous functions by {prf:ref}`thm-trigonometric-polynomials-dense`(1). Hence
{prf:ref}`lem-sidon-exponential-moment` with $\lambda=2pL$ gives

$$
\mathbb{E}(Z(X))\le\int_G\exp(2pL|P|)\,dm\le4\exp(4p^2L^2C^2N)=4\cdot2^{pN/64} .
$$

By Markov's inequality ({prf:ref}`prop-markov-inequality`) the probability of $Z(X)\geq2^{pN/32}$ is at most $4\cdot2^{-pN/64}\le\frac14$.
The number $|X|$ has the expectation $pN$ and the variance $p(1-p)N\le pN$ ({prf:ref}`prop-random-subsets-and-graphs`(1) and
{prf:ref}`thm-binomial-distribution`). By Chebyshev's inequality ({prf:ref}`thm-chebyshev-inequality`) the probability of $|X|\le\frac12pN$
is at most $\frac4{pN}\le\frac1{64}$. So there is a set $X\subseteq F$ with

$$
M=|X|\geq\tfrac12pN\geq128\qquad\text{and}\qquad Z(X)\le2^{pN/32}\le2^{M/16} .
$$

*Removal of the relations.* Let $Y$ be a random subset of $X$ that contains each element with probability $\frac12$, independently of the
others. Since $Y$ and $X\setminus Y$ have the same distribution, $|Y|\geq\frac M2$ with probability at least $\frac12$. The expected number
of the relations $b$ on $X$ with $|\operatorname{supp}b|\geq\frac M4$ and $\operatorname{supp}b\subseteq Y$ is at most
$2^{M/16}2^{-M/4}=2^{-3M/16}<\frac12$. So there is a set $Y\subseteq X$ with $|Y|\geq\frac M2$ such that $|\operatorname{supp}b|<\frac M4$
for every relation $b$ on $Y$. We choose a relation $b$ on $Y$ whose support is as large as possible, possibly $b=0$, and let
$Y'=Y\setminus\operatorname{supp}b$. If there were a relation $b'\neq0$ on $Y'$, then the supports of $b$ and $b'$ would be disjoint, and
$b+b'$ would be a relation on $Y$ with a larger support. So $Y'$ is $L$-independent, and

$$
|Y'|\geq\frac M2-\frac M4\geq\frac{pN}8>10^{-5}C^{-2}L^{-2}N .
$$

(2) By (1) with $L=2H$ every finite set $F\subseteq E$ has a $2H$-independent subset with at least $\theta|F|$ elements, where
$\theta=\frac14\cdot10^{-5}C^{-2}H^{-2}$. By {prf:ref}`lem-independent-extraction-from-levels` $E$ has the property $\mathrm{PP}_H(\gamma')$
with

$$
\gamma'=\frac\theta{2^{17}H}=\frac{10^{-5}}{2^{19}}C^{-2}H^{-3}\geq10^{-11}C^{-2}H^{-3} .
$$
:::

The assumption that $\widehat G$ is torsion-free cannot be omitted. If $\widehat G$ has more than one element and $\chi^2=1$ for all
$\chi\in\widehat G$, then the set $E=\{\chi\}$ with $\chi\neq1$ is a Sidon set, but the only $2$-independent subset of $\widehat G$ is the
empty set, by {prf:ref}`prop-height-independent-sets`(2). For $H=1$ there is a characterisation without this assumption,
{prf:ref}`thm-pisier-characterisation-sidon` below.

(sec-sidon-proportional-characterisations)=
## Characterisations by subsets of proportional size

:::{prf:theorem} Sidon sets in torsion-free groups
:label: thm-sidon-sets-torsion-free

Let $G$ be a compact Hausdorff abelian group whose group of characters $\widehat G$ is torsion-free, for example $G=\mathbb{T}$ with
$\widehat G=\mathbb{Z}$, and let $E\subseteq\widehat G$ be a set with $1\notin E$. The following statements are equivalent.

- (a) The set $E$ is a Sidon set.
- (b) For every integer $H\geq1$ there is $\gamma>0$ such that $E$ has the property $\mathrm{PP}_H(\gamma)$.
- (c) There is $\gamma>0$ such that $E$ has the property $\mathrm{PP}_1(\gamma)$.
- (d) There is $\delta>0$ such that every finite set $F\subseteq E$ has a quasi-independent subset with at least $\delta|F|$ elements.
- (e) For every $\varepsilon>0$ there is $\delta>0$ such that every finite set $F\subseteq E$ has a subset $F'$ with $|F'|\geq\delta|F|$ and
  $c(F')\geq1-\varepsilon$.
:::

:::{prf:proof}
(a) implies (b) by {prf:ref}`thm-weighted-independent-extraction`(2) with $C=C(E)$.

(b) implies (e). Let $H$ be an integer with $H\geq1/\varepsilon$, and let $\gamma$ be as in (b). For a finite set $F\subseteq E$ and the
constant weight $1$ we obtain an $H$-independent set $F'\subseteq F$ with $|F'|\geq\gamma|F|$, and $c(F')\geq1-\frac1H\geq1-\varepsilon$ by
{prf:ref}`lem-proportional-independence-sidon-constant`.

(e) implies (d). Let $\delta$ be the number in (e) for $\varepsilon=\frac12$, let $F\subseteq E$ be finite, and let $F'$ be as in (e). Then
$C(F')\le1/c(F')\le2$ ({prf:ref}`prop-sidon-constant-elementary`(1)). By {prf:ref}`thm-weighted-independent-extraction`(1), applied to the
set $F'$ with $C=2$ and $L=1$, $F'$ has a quasi-independent subset with at least $\frac14\cdot10^{-5}|F'|\geq\frac14\cdot10^{-5}\delta|F|$
elements.

(d) implies (c). Let $F\subseteq E$ be finite, and let $F'\subseteq F$ be quasi-independent with $|F'|\geq\delta|F|$. We may assume that
$\delta\le1$. By {prf:ref}`prop-dissociated-sets-are-sidon`(1) $C(F')\le3\sqrt3$. By {prf:ref}`thm-weighted-independent-extraction`(1),
applied to the set $F'$ with $C=3\sqrt3$ and $L=2$, $F'$ has a $2$-independent subset with at least $\theta|F|$ elements, where
$\theta=10^{-5}\delta/108$. So {prf:ref}`lem-independent-extraction-from-levels` with $H=1$ shows that $E$ has the property
$\mathrm{PP}_1(\theta/2^{17})$.

(c) implies (a) by {prf:ref}`prop-weighted-quasi-independence-sidon`, since we may assume that $\gamma\le1$.
:::

The proof shows more. In each implication the new constant depends only on the given ones. For example, the Sidon constant of $E$ is bounded
by a number that depends only on the number $\delta$ in (d). In arbitrary discrete abelian groups the statements (a), (c), and (d) are still
equivalent. This is Pisier's characterisation of the Sidon sets, {prf:ref}`thm-pisier-characterisation-sidon`, which is stated here without
proof. For all groups the implication from (3) to (1) in that theorem is {prf:ref}`prop-weighted-quasi-independence-sidon`. For torsion-free
groups this page contains a complete proof: the equivalence of (1), (2), and (3) is a part of {prf:ref}`thm-sidon-sets-torsion-free`, (1)
implies (4) with $F'=F$, and (4) implies (2) by {prf:ref}`thm-weighted-independent-extraction`(1) with $L=1$, applied to the sets $F'$.

:::{prf:theorem} Pisier's characterisation of Sidon sets
:label: thm-pisier-characterisation-sidon

Let $G$ be a compact Hausdorff abelian group, and let $E\subseteq\widehat G$ be a set with $1\notin E$. The following statements are
equivalent.

1. The set $E$ is a Sidon set.
1. There is $\delta>0$ such that every finite set $F\subseteq E$ has a quasi-independent subset with at least $\delta|F|$ elements.
1. There is $\gamma>0$ such that $E$ has the property $\mathrm{PP}_1(\gamma)$: for every finite set $F\subseteq E$ and every function
   $w\colon F\to[0,\infty)$ there is a quasi-independent set $F'\subseteq F$ with $\sum_{\chi\in F'}w(\chi)\geq\gamma\sum_{\chi\in
   F}w(\chi)$.
1. There are $\delta>0$ and $C<\infty$ such that every finite set $F\subseteq E$ has a subset $F'$ with $|F'|\geq\delta|F|$ and $C(F')\le
   C$.
:::

The assumption $1\notin E$ is needed, because $\{1\}$ is a Sidon set without a nonempty quasi-independent subset. For the Sidon property
itself it is harmless, since a set $E$ is a Sidon set if and only if $E\setminus\{1\}$ is one, by
{prf:ref}`prop-sidon-constant-elementary`(2) and (3).

It is not obvious from the definition that the union of two Sidon sets is a Sidon set. The characterisations by weighted subsets make it
easy to see. The proof of the next corollary uses {prf:ref}`thm-pisier-characterisation-sidon`, which is stated here without proof. If
$\widehat G$ is torsion-free, it needs only {prf:ref}`thm-sidon-sets-torsion-free`, and it is then complete.

:::{prf:corollary} Unions of Sidon sets
:label: cor-union-of-sidon-sets

Let $G$ be a compact Hausdorff abelian group, and let $E_1,E_2\subseteq\widehat G$ be Sidon sets. Then $E_1\cup E_2$ is a Sidon set.
:::

:::{prf:proof}
For $i=1,2$ the set $E_i'=E_i\setminus\{1\}$ is a Sidon set by {prf:ref}`prop-sidon-constant-elementary`(2). By
{prf:ref}`thm-pisier-characterisation-sidon`, or by {prf:ref}`thm-sidon-sets-torsion-free` if $\widehat G$ is torsion-free, it has the
property $\mathrm{PP}_1(\gamma_i)$ with a number $\gamma_i\in(0,1]$. By {prf:ref}`prop-proportional-independence-properties`(5) the set
$E_1'\cup E_2'$ has the property $\mathrm{PP}_1(\gamma)$ with $\gamma=\gamma_1\gamma_2/(\gamma_1+\gamma_2)>0$, and so it is a Sidon set by
{prf:ref}`prop-weighted-quasi-independence-sidon`. By {prf:ref}`prop-sidon-constant-elementary`(3) it remains a Sidon set if we add the
character $1$, and $E_1\cup E_2$ is a subset of the resulting set.
:::

In particular every finite union of quasi-independent sets is a Sidon set. For these sets the bound of
{prf:ref}`prop-weighted-quasi-independence-sidon` is explicit: one of $k$ quasi-independent sets carries at least the fraction $\frac1k$ of
every weight, so that the union $E$ satisfies $C(E)\le3\sqrt6\,k^{3/2}$. Whether every Sidon set of nonzero integers is such a union is the
subject of [](#sec-quasi-independent-partitions).

% history

Sidon proved in 1927 that the Fourier series of a continuous function converges absolutely if its frequencies form a lacunary sequence, that
is, a sequence of positive integers in which the quotients of consecutive terms are at least a constant $q>1$
{cite:p}`Sidon1927,Sidon1927Lucken`, as Graham and Hare report (Theorem 1.2.6, p. 3, and p. 15 of {cite}`GrahamHare2013`). This is the
property of {prf:ref}`prop-sidon-sets-absolute-convergence`, and the sets that have it are now named after him (p. 93 of
{cite}`GrahamHare2013`). The $B_2$ sets of number theory have the same name, because Sidon coined the term $B_2$ set (p. 113 of
{cite}`GrahamHare2013`).

Rudin studied in 1960 the growth of the $L^p$ norms of polynomials with frequencies in a Sidon set of integers {cite:p}`Rudin1960Gaps`. By
Graham and Hare's account he showed that for $p>2$ they are at most a constant times $\sqrt p$ times the $L^2$ norm, and he discovered many
arithmetic properties of the sets for which such norms are controlled (p. 112 of {cite}`GrahamHare2013`).
{prf:ref}`lem-sidon-exponential-moment` is an estimate of the same kind for exponential moments, and
{prf:ref}`cor-sidon-sets-in-progressions` is a consequence that Graham and Hare derive from the bound for the $L^p$ norms (Corollary 6.3.13,
p. 106 of {cite}`GrahamHare2013`). Hartman and Ryll-Nardzewski introduced the interpolation sets of {prf:ref}`def-interpolation-set` in 1964
{cite:p}`HartmanRyllNardzewski1964`, as sets on which every bounded function extends to an almost periodic function (pp. 49–50 of
{cite}`GrahamHare2013`). Drury proved in 1970 that the union of two Sidon sets is a Sidon set, with a constant that depends only on the
constants of the two sets (Corollary, p. 162 of {cite}`Drury1970`). He deduced this from a theorem on a single Sidon set $E$ of characters
of a compact abelian group $G$. It says that for every $\varepsilon$ with $0<\varepsilon\leq1$ there is a regular complex Borel measure
$\mu$ on $G$ such that $\widehat\mu=1$ on $E$, $|\widehat\mu|\leq\varepsilon$ outside of $E$, and $\|\mu\|\leq4C(E)^4/\varepsilon$. The
proof takes an average of convolutions with Riesz products (Theorem, pp. 162–163 of {cite}`Drury1970`). Drury adds that the corollary was
already known in certain cases, and refers to the note of Malliavin-Brameret and Malliavin of 1967 (p. 162 and note 3, p. 163 of
{cite}`Drury1970`) {cite:p}`MalliavinBrameretMalliavin1967`. Graham and Hare report that his proof was the first one of the union theorem
(pp. 102 and 112 of {cite}`GrahamHare2013`).

Pisier announced in 1983 that a set of characters that does not contain $1$ is a Sidon set if and only if each of its finite subsets has a
quasi-independent subset of proportional size (Theorem 2, p. 89 of {cite}`Pisier1983`). Bourgain gave another proof in 1985, and added the
characterisation by weights to the equivalent conditions (pp. 138–139 of {cite}`Bourgain1985`). He remarked that for torsion-free groups a
modification of the argument gives the corresponding statements for relations with larger coefficients (p. 144 of {cite}`Bourgain1985`).
Graham and Hare present the characterisation in their book with a proof that is derived from Bourgain's and follows an exposition of Li and
Queffélec (Theorem 7.2.1, p. 118, and Section 7.5 of {cite}`GrahamHare2013`). Hare and Yang proved in 2019 that a set of characters of a
compact abelian group whose dual group is torsion-free, without the character $1$, is a Sidon set if and only if its finite subsets have
subsets of proportional size that are independent of any given height, or whose Sidon constants are as close to one as one likes (Theorem
3.5, p. 806 of {cite}`HareYang2019`).

Lupini's preprint of 2026, which has not been refereed, works with the constants $C$ and $c$ of finite sets of integers and with the
property $\mathrm{PP}_H(\alpha)$ (Sections 1.2 and 3.2 of {cite}`LupiniSidon2026`). {prf:ref}`thm-weighted-independent-extraction` is proved
there for integers and without explicit constants (Lemma 3.4 of {cite}`LupiniSidon2026`). The preprint treats equal weights with the
strategy of Hare and Yang, and arbitrary weights in the manner of Bourgain's remark. The proofs of {prf:ref}`lem-sidon-exponential-moment`,
{prf:ref}`lem-independent-extraction-from-levels`, and {prf:ref}`thm-weighted-independent-extraction` on this page follow that proof. The
preprint also contains the bounds of {prf:ref}`prop-dissociated-sets-are-sidon`(2) and
{prf:ref}`lem-proportional-independence-sidon-constant` for sets of integers (Section 3.3 of {cite}`LupiniSidon2026`), and it derives the
Sidon property of interpolation sets from the open mapping theorem (Section 7.1 of {cite}`LupiniSidon2026`). For quasi-independent sets
Graham and Hare give the bound $6\sqrt6$ for the Sidon constant, and $3\sqrt6$ if no element has the order $2$ (Remarks 6.2.13, pp. 100–101
of {cite}`GrahamHare2013`). They obtain these bounds from a difference of two Riesz products (Exercise 6.6.5, p. 115 of
{cite}`GrahamHare2013`). The bound $3\sqrt3$ of {prf:ref}`prop-dissociated-sets-are-sidon`(1) comes from the average over all rotations in
{prf:ref}`lem-quasi-independent-test-polynomial`. Graham and Hare (p. 94 of {cite}`GrahamHare2013`) and Hare and Yang (Definition 2.1, p.
799 of {cite}`HareYang2019`) define the Sidon constant by the interpolation property of {prf:ref}`thm-sidon-interpolation`(1), which gives
the same number.

% formalisation-note

Mathlib and Tau Ceti have no Sidon sets in the sense of harmonic analysis, no interpolation sets, and no Riesz products. The dissociated
sets, that is, the quasi-independent sets of this page, are in `Mathlib/Combinatorics/Additive/Dissociation.lean`. The file
`TauCeti/Combinatorics/Additive/Sidon/Basic.lean` is about the additive notion of {prf:ref}`ex-additive-sidon-sets`, for finite sets.
