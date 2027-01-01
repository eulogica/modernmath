(sec-dimension-of-noetherian-local-rings)=
# Dimension of Noetherian local rings

The dimension of a Noetherian local ring is the greatest length of a chain of its prime ideals. It is also the least number of elements of the
maximal ideal $\mathfrak{m}$ that generate an ideal with a quotient ring of finite length, and it is the degree of the polynomial that gives the
length of $A/\mathfrak{m}^{n+1}$ for all large $n$, where $A$ is the ring. For example, the local ring of the curve $Y^2=X^3$ at the origin has
dimension $1$: its quotient by the class of $X$ has length $2$, and the length of $A/\mathfrak{m}^{n+1}$ is $2n+1$.

This page contains a lemma on quotients of finite length ({prf:ref}`lem-quotients-of-finite-length`); Hilbert–Samuel functions
({prf:ref}`def-hilbert-samuel-function`), their polynomials ({prf:ref}`thm-hilbert-samuel-polynomial`), and exact sequences
({prf:ref}`prop-hilbert-samuel-polynomials-and-exact-sequences`); the dimension theorem ({prf:ref}`thm-dimension-theorem`); systems of parameters
({prf:ref}`def-system-of-parameters`), the dimension of quotients ({prf:ref}`prop-quotients-by-elements-of-the-maximal-ideal`), and numbers of
generators ({prf:ref}`cor-heights-and-numbers-of-generators`), with regular local rings ({prf:ref}`def-regular-local-ring`); the dimension of the
source, the target, and the fibre of a local homomorphism ({prf:ref}`thm-dimension-of-the-closed-fibre`); completions and rings of power series
({prf:ref}`lem-noetherian-power-series-rings`, {prf:ref}`cor-dimension-of-polynomial-and-power-series-rings`, and
{prf:ref}`prop-dimension-of-the-completion`); the multiplicity ({prf:ref}`def-multiplicity-of-an-ideal` and
{prf:ref}`prop-properties-of-the-multiplicity`); and the local rings of hypersurfaces ({prf:ref}`prop-multiplicity-of-hypersurfaces`) with further
examples ({prf:ref}`ex-parameters-and-multiplicities`).

**Conventions.** Rings on this page are commutative with $1$. Unless something else is said, $A$ is a Noetherian local ring
({prf:ref}`def-local-ring`) with the maximal ideal $\mathfrak{m}$ and the residue field $\kappa=A/\mathfrak{m}$, and $M$ is a finitely
generated $A$-module. The length is denoted by $\ell$ ({prf:ref}`def-length-of-a-module`). The dimension of rings and modules is that of
{prf:ref}`def-ring-krull-dimension` and {prf:ref}`def-dimension-of-a-module`, and heights are those of
{prf:ref}`def-height-of-a-prime-ideal`. Numerical polynomials are those of {prf:ref}`lem-numerical-polynomials`. An ideal $\mathfrak{q}$
of $A$ is $\mathfrak{m}$-*primary* if it is a primary ideal with the radical $\mathfrak{m}$ ({prf:ref}`def-primary-ideal`). A local
homomorphism of local rings is a homomorphism that takes the maximal ideal of the source into the maximal ideal of the target.

(sec-hilbert-samuel-functions)=
## Hilbert–Samuel functions

:::{prf:lemma} Quotients of finite length
:label: lem-quotients-of-finite-length

Let $M\neq0$, and let $I\subseteq\mathfrak{m}$ be an ideal. The following are equivalent.

1. The module $M/IM$ has finite length.
1. The ideal $I+\operatorname{Ann}(M)$ is $\mathfrak{m}$-primary.
1. There is $s\geq1$ with $\mathfrak{m}^s\subseteq I+\operatorname{Ann}(M)$.
1. The only prime ideal in $\operatorname{Supp}M$ that contains $I$ is $\mathfrak{m}$.

In particular, $I$ is $\mathfrak{m}$-primary if and only if $A/I$ has finite length, and if and only if $\mathfrak{m}^s\subseteq I$ for some $s\geq1$.
:::

:::{prf:proof}
By {prf:ref}`prop-support-of-finitely-generated-modules`(3) the set $\operatorname{Supp}(M/IM)$ consists of the prime ideals in
$\operatorname{Supp}M$ that contain $I$, and these are the prime ideals that contain $J=I+\operatorname{Ann}(M)$. It contains $\mathfrak{m}$,
since $M/IM\neq0$ by Nakayama's lemma ({prf:ref}`thm-nakayama`). By {prf:ref}`thm-finite-length-and-support` the module $M/IM$ has finite
length if and only if all these prime ideals are maximal, that is, equal to $\mathfrak{m}$. So (1) and (4) are equivalent. If (4) holds, then
$\sqrt{J}=\mathfrak{m}$ by {prf:ref}`thm-radical-intersection-of-primes`, and $J$ is primary by {prf:ref}`prop-primary-ideals`(2). So
(4) implies (2). {prf:ref}`prop-power-of-the-radical` shows that (2) implies (3). If (3) holds, then a prime ideal that contains $J$
contains $\mathfrak{m}^s$ and hence $\mathfrak{m}$, so (4) holds. The last claim is the case $M=A$.
:::

:::{prf:definition} Hilbert–Samuel function
:label: def-hilbert-samuel-function

Let $\mathfrak{q}$ be an $\mathfrak{m}$-primary ideal of $A$. The *Hilbert–Samuel function* of $M$ with respect to $\mathfrak{q}$ is the
function
$$
\chi_M^{\mathfrak{q}}\colon\mathbb{N}\to\mathbb{N},\qquad\chi_M^{\mathfrak{q}}(n)=\ell(M/\mathfrak{q}^{n+1}M).
$$
Its values are finite by {prf:ref}`lem-quotients-of-finite-length`, because $\mathfrak{q}^{n+1}$ contains a power of $\mathfrak{m}$. The
Hilbert–Samuel function of $A$ is $\chi_A^{\mathfrak{m}}$.
:::

The associated graded ring $\operatorname{gr}_{\mathfrak{q}}(A)$ and the graded module
$\operatorname{gr}_{\mathfrak{q}}(M)=\bigoplus_{n\geq0}\mathfrak{q}^nM/\mathfrak{q}^{n+1}M$ are those of {prf:ref}`def-rees-algebra`. The
component of degree $0$ of $\operatorname{gr}_{\mathfrak{q}}(A)$ is the ring $A/\mathfrak{q}$, which is Artinian. If $\mathfrak{q}$ is generated
by $r$ elements, then their classes in $\mathfrak{q}/\mathfrak{q}^2$ generate $\operatorname{gr}_{\mathfrak{q}}(A)$ as an algebra over
$A/\mathfrak{q}$, and $\operatorname{gr}_{\mathfrak{q}}(M)$ is a finitely generated module over $\operatorname{gr}_{\mathfrak{q}}(A)$
({prf:ref}`thm-rees-algebra`(1) and (3)). So the results of [](#sec-hilbert-polynomials) on standard graded rings hold for
$\operatorname{gr}_{\mathfrak{q}}(M)$, and in particular its dimension and its degree $e(\operatorname{gr}_{\mathfrak{q}}(M))$ are defined.

:::{prf:theorem} Hilbert–Samuel polynomial
:label: thm-hilbert-samuel-polynomial

Let $M\neq0$, and let $\mathfrak{q}$ be an $\mathfrak{m}$-primary ideal.

1. There is a unique polynomial $P_M^{\mathfrak{q}}\in\mathbb{Q}[t]$ with $\chi_M^{\mathfrak{q}}(n)=P_M^{\mathfrak{q}}(n)$ for all
   sufficiently large $n$, the *Hilbert–Samuel polynomial*. It is a numerical polynomial.
1. The degree of $P_M^{\mathfrak{q}}$ is $\delta=\dim\operatorname{gr}_{\mathfrak{q}}(M)$, and its leading coefficient is
   $e(\operatorname{gr}_{\mathfrak{q}}(M))/\delta!$. If $\mathfrak{q}$ is generated by $r$ elements, then $\delta\leq r$.
1. The degree of $P_M^{\mathfrak{q}}$ does not depend on $\mathfrak{q}$. We denote it by $d(M)$.
:::

:::{prf:proof}
(1) and (2) Put $G=\operatorname{gr}_{\mathfrak{q}}(M)$. It is not $0$, since $M/\mathfrak{q}M\neq0$ by {prf:ref}`thm-nakayama`. The
submodules of $\mathfrak{q}^nM/\mathfrak{q}^{n+1}M$ over $A$ and over $A/\mathfrak{q}$ are the same. So
$H_G(n)=\ell(\mathfrak{q}^nM/\mathfrak{q}^{n+1}M)$, and $\chi_M^{\mathfrak{q}}(n)=\sum_{i=0}^nH_G(i)$ by
{prf:ref}`prop-additivity-of-length`(1).

If $\delta=0$, then by {prf:ref}`thm-hilbert-polynomial` we have $H_G(i)=0$ for all large $i$, and
$\chi_M^{\mathfrak{q}}(n)=\sum_iH_G(i)=e(G)$ for all large $n$. Let $\delta>0$. Then
$\chi_M^{\mathfrak{q}}(n+1)-\chi_M^{\mathfrak{q}}(n)=H_G(n+1)=P_G(n+1)$ for all large $n$, and $P_G$ has the degree $\delta-1$ and the leading
coefficient $e(G)/(\delta-1)!$. By {prf:ref}`lem-numerical-polynomials`(2), where we extend $\chi_M^{\mathfrak{q}}$ by $0$ to the negative
integers, there is a polynomial $P$ of degree $\delta$ with $\chi_M^{\mathfrak{q}}(n)=P(n)$ for all large $n$. If $c$ is its leading coefficient,
then $P(t+1)-P(t)$ has the leading coefficient $\delta c$. So $c=e(G)/\delta!$. The polynomial is unique, because it is determined by its values
at large integers, and it is numerical by {prf:ref}`lem-numerical-polynomials`(1). If $\mathfrak{q}$ is generated by $r$ elements, then
$(1-t)^rh_G(t)$ is a polynomial by {prf:ref}`thm-hilbert-serre`. So the pole order of $h_G$ at $t=1$, which is $\delta$ by
{prf:ref}`thm-pole-order-and-dimension`, is at most $r$.

(3) By {prf:ref}`lem-quotients-of-finite-length` there is $s\geq1$ with $\mathfrak{m}^s\subseteq\mathfrak{q}\subseteq\mathfrak{m}$. So
$\mathfrak{m}^{s(n+1)}M\subseteq\mathfrak{q}^{n+1}M\subseteq\mathfrak{m}^{n+1}M$, and
$$
\chi_M^{\mathfrak{m}}(n)\leq\chi_M^{\mathfrak{q}}(n)\leq\chi_M^{\mathfrak{m}}(s(n+1)-1)
$$
for all $n$. For large $n$ these are the values of polynomials with positive leading coefficients, and the first and the last one have the same
degree. So $P_M^{\mathfrak{q}}$ and $P_M^{\mathfrak{m}}$ have the same degree.
:::

:::{prf:proposition} Hilbert–Samuel polynomials and exact sequences
:label: prop-hilbert-samuel-polynomials-and-exact-sequences

Let $\mathfrak{q}$ be an $\mathfrak{m}$-primary ideal.

1. Let $0\to M'\to M\to M''\to0$ be an exact sequence of nonzero finitely generated modules. Then the polynomials
   $P_M^{\mathfrak{q}}-P_{M''}^{\mathfrak{q}}$ and $P_{M'}^{\mathfrak{q}}$ have the same degree and the same leading coefficient. In particular
   $d(M)=\max(d(M'),d(M''))$.
1. Let $M\neq0$, and let $x\in\mathfrak{m}$ be such that the multiplication by $x$ is injective on $M$. Then $d(M/xM)\leq d(M)-1$.
:::

:::{prf:proof}
(1) We regard $M'$ as a submodule of $M$, with $M''=M/M'$. The kernel of $M/\mathfrak{q}^{n+1}M\to M''/\mathfrak{q}^{n+1}M''$ is
$(M'+\mathfrak{q}^{n+1}M)/\mathfrak{q}^{n+1}M\cong M'/(M'\cap\mathfrak{q}^{n+1}M)$. So by {prf:ref}`prop-additivity-of-length`(1)
$$
\chi_M^{\mathfrak{q}}(n)-\chi_{M''}^{\mathfrak{q}}(n)=\varphi(n),\qquad\varphi(n)=\ell\bigl(M'/(M'\cap\mathfrak{q}^{n+1}M)\bigr).
$$
By the Artin–Rees lemma ({prf:ref}`thm-artin-rees`) there is $c\geq0$ with
$\mathfrak{q}^{n+1}M'\subseteq M'\cap\mathfrak{q}^{n+1}M\subseteq\mathfrak{q}^{n+1-c}M'$ for all $n\geq c$. Hence
$\chi_{M'}^{\mathfrak{q}}(n)\geq\varphi(n)\geq\chi_{M'}^{\mathfrak{q}}(n-c)$ for $n\geq c$. For large $n$ the function $\varphi$ is given by the
polynomial $P_M^{\mathfrak{q}}-P_{M''}^{\mathfrak{q}}$. The quotient of the two outer terms has the limit $1$ for $n\to\infty$. So the quotient
of $P_M^{\mathfrak{q}}(n)-P_{M''}^{\mathfrak{q}}(n)$ and $P_{M'}^{\mathfrak{q}}(n)$ has the limit $1$ as well, and this is the first claim. The
second claim follows, since all leading coefficients are positive.

(2) By {prf:ref}`thm-nakayama` the module $M/xM$ is not $0$. We apply item (1) to $0\to M\xrightarrow{x}M\to M/xM\to0$. The polynomials
$P_M^{\mathfrak{q}}-P_{M/xM}^{\mathfrak{q}}$ and $P_M^{\mathfrak{q}}$ have the same degree and the same leading coefficient. So the degree of
$P_{M/xM}^{\mathfrak{q}}$ is smaller than the degree of $P_M^{\mathfrak{q}}$.
:::

(sec-dimension-theorem)=
## The dimension theorem

:::{prf:theorem} Dimension theorem
:label: thm-dimension-theorem

Let $M\neq0$. The following three numbers are equal.

1. The dimension $\dim M$.
1. The degree $d(M)$ of the Hilbert–Samuel polynomials of $M$.
1. The least $s\geq0$ for which there are $x_1,\dots,x_s\in\mathfrak{m}$ such that $M/(x_1,\dots,x_s)M$ has finite length.

In particular, $\dim M$ is finite, $\dim A$ is the least number of generators of an $\mathfrak{m}$-primary ideal of $A$, and
$\dim\operatorname{gr}_{\mathfrak{q}}(A)=\dim A$ for every $\mathfrak{m}$-primary ideal $\mathfrak{q}$.
:::

:::{prf:proof}
Let $\delta(M)$ be the number in item (3). It exists, because $\mathfrak{m}$ is finitely generated and $M/\mathfrak{m}M$ has finite length.

*Step 1: $\dim M\leq d(M)$.* We use induction on $d(M)$. By {prf:ref}`thm-prime-filtration` there is a chain
$0=M_0\subsetneq\dots\subsetneq M_n=M$ with $M_i/M_{i-1}\cong A/\mathfrak{p}_i$ for prime ideals $\mathfrak{p}_i$. By
{prf:ref}`prop-dimension-of-modules`(2) and {prf:ref}`prop-hilbert-samuel-polynomials-and-exact-sequences`(1) the numbers $\dim M$
and $d(M)$ are the maxima of the numbers $\dim(A/\mathfrak{p}_i)$ and $d(A/\mathfrak{p}_i)$. So we can assume that $M=A/\mathfrak{p}$ for a prime
ideal $\mathfrak{p}$. Let $\mathfrak{p}=\mathfrak{p}_0\subsetneq\mathfrak{p}_1\subsetneq\dots\subsetneq\mathfrak{p}_e$ be a chain of prime
ideals. We have to show that $e\leq d(M)$. This is clear for $e=0$. Let $e\geq1$, and choose $x\in\mathfrak{p}_1\setminus\mathfrak{p}$. The
multiplication by $x$ is injective on $M$, so $0\leq d(M/xM)\leq d(M)-1$ by
{prf:ref}`prop-hilbert-samuel-polynomials-and-exact-sequences`(2). This is impossible for $d(M)=0$, so in this case $e=0$. For $d(M)>0$ we
have $\dim(M/xM)\leq d(M)-1$ by the induction hypothesis. The annihilator of $M/xM$ is $\mathfrak{p}+xA\subseteq\mathfrak{p}_1$. So
$e-1\leq\dim(M/xM)$, and $e\leq d(M)$.

*Step 2: $d(M)\leq\delta(M)$.* Let $x_1,\dots,x_s\in\mathfrak{m}$ be such that $M/(x_1,\dots,x_s)M$ has finite length. We replace $A$ by
$A'=A/\operatorname{Ann}(M)$. This does not change the submodules $\mathfrak{m}^nM$, nor the lengths, so it does not change $d(M)$. By
{prf:ref}`lem-quotients-of-finite-length` the ideal of $A'$ that is generated by the classes of $x_1,\dots,x_s$ is primary for the maximal ideal
of $A'$. So $d(M)\leq s$ by {prf:ref}`thm-hilbert-samuel-polynomial`(2) and (3).

*Step 3: $\delta(M)\leq\dim M$.* By Steps 1 and 2 the dimension of $M$ is finite. We use induction on it. If $\dim M=0$, then
$\operatorname{Supp}M=\{\mathfrak{m}\}$, and $M$ has finite length by {prf:ref}`thm-finite-length-and-support`. So $\delta(M)=0$. Let
$\dim M>0$. By {prf:ref}`thm-finitely-many-minimal-primes`(2) there are only finitely many minimal elements $\mathfrak{p}$ of
$\operatorname{Supp}M$ with $\dim(A/\mathfrak{p})=\dim M$. They are different from $\mathfrak{m}$. By {prf:ref}`prop-prime-avoidance`(1)
there is $x\in\mathfrak{m}$ that is in none of them. By {prf:ref}`prop-support-of-finitely-generated-modules`(3) a prime ideal in
$\operatorname{Supp}(M/xM)$ is in $\operatorname{Supp}M$ and contains $x$. So it is different from these $\mathfrak{p}$. A prime ideal
$\mathfrak{p}'\in\operatorname{Supp}M$ with $\dim(A/\mathfrak{p}')=\dim M$ is minimal in $\operatorname{Supp}M$. So
{prf:ref}`prop-dimension-of-modules`(1) gives $\dim(M/xM)<\dim M$. Here $M/xM\neq0$ by {prf:ref}`thm-nakayama`. If
$x_1,\dots,x_s\in\mathfrak{m}$ are such that $M/(x,x_1,\dots,x_s)M$ has finite length, then $\delta(M)\leq s+1$. So
$\delta(M)\leq\delta(M/xM)+1\leq\dim(M/xM)+1\leq\dim M$ by the induction hypothesis.

The last claims are the case $M=A$, with {prf:ref}`lem-quotients-of-finite-length` and {prf:ref}`thm-hilbert-samuel-polynomial`(2).
:::

:::{prf:definition} Systems of parameters
:label: def-system-of-parameters

Let $M\neq0$ have the dimension $d$. Elements $x_1,\dots,x_d\in\mathfrak{m}$ are a *system of parameters* of $M$ if $M/(x_1,\dots,x_d)M$ has
finite length. Elements $x_1,\dots,x_r\in\mathfrak{m}$ are *part of a system of parameters* of $M$ if there are
$x_{r+1},\dots,x_d\in\mathfrak{m}$ such that $x_1,\dots,x_d$ is a system of parameters.
:::

By {prf:ref}`thm-dimension-theorem` every nonzero finitely generated module has a system of parameters. By
{prf:ref}`lem-quotients-of-finite-length` elements $x_1,\dots,x_d$ of $\mathfrak{m}$ with $d=\dim A$ are a system of parameters of $A$ if and
only if they generate an $\mathfrak{m}$-primary ideal.

:::{prf:proposition} Quotients by elements of the maximal ideal
:label: prop-quotients-by-elements-of-the-maximal-ideal

Let $M\neq0$, and let $x_1,\dots,x_r\in\mathfrak{m}$.

1. We have $\dim M/(x_1,\dots,x_r)M\geq\dim M-r$. Equality holds if and only if $x_1,\dots,x_r$ is part of a system of parameters of $M$.
1. Let $x\in\mathfrak{m}$. If $x$ is in none of the prime ideals $\mathfrak{p}\in\operatorname{Supp}M$ with $\dim(A/\mathfrak{p})=\dim M$,
   then $\dim(M/xM)=\dim M-1$. Otherwise $\dim(M/xM)=\dim M$. The first case holds if the multiplication by $x$ is injective on $M$.
1. If $x_1,\dots,x_r$ is an $M$-regular sequence, then it is part of a system of parameters of $M$. So $r\leq\dim M$.
:::

:::{prf:proof}
(1) Put $N=M/(x_1,\dots,x_r)M$. It is not $0$ by {prf:ref}`thm-nakayama`. Let $y_1,\dots,y_s$ be a system of parameters of $N$, with
$s=\dim N$. Then the module
$$
N/(y_1,\dots,y_s)N\cong M/(x_1,\dots,x_r,y_1,\dots,y_s)M
$$
has finite length, so $\dim M\leq r+s$ by {prf:ref}`thm-dimension-theorem`. If equality
holds, then the elements $x_1,\dots,x_r$ and $y_1,\dots,y_s$ together are a system of parameters of $M$. Conversely let $x_1,\dots,x_d$ be a
system of parameters of $M$, where $d=\dim M$. Then $N/(x_{r+1},\dots,x_d)N$ has finite length, so $\dim N\leq d-r$.

(2) By {prf:ref}`prop-support-of-finitely-generated-modules`(3) the set $\operatorname{Supp}(M/xM)$ consists of the prime ideals in
$\operatorname{Supp}M$ that contain $x$. If one of the prime ideals $\mathfrak{p}$ in the statement contains $x$, then
$\dim(M/xM)\geq\dim(A/\mathfrak{p})=\dim M$ by {prf:ref}`prop-dimension-of-modules`(1), and equality holds. If none of them contains $x$,
then $\dim(M/xM)<\dim M$ by the same proposition, and equality holds in item (1) with $r=1$. The prime ideals $\mathfrak{p}$ in the statement are
minimal in $\operatorname{Supp}M$, that is, minimal over $\operatorname{Ann}(M)$. So they are associated to $M$
({prf:ref}`prop-minimal-primes-are-associated`), and each of their elements annihilates a nonzero element of $M$. This gives the last
claim.

(3) By item (2) and induction $\dim M/(x_1,\dots,x_r)M=\dim M-r$, and we apply item (1).
:::

:::{prf:corollary} Heights and numbers of generators
:label: cor-heights-and-numbers-of-generators

1. The least number of generators of $\mathfrak{m}$ is $\dim_{\kappa}(\mathfrak{m}/\mathfrak{m}^2)$, and
   $\dim A\leq\dim_{\kappa}(\mathfrak{m}/\mathfrak{m}^2)$.
1. Let $R$ be a Noetherian ring and $\mathfrak{p}$ a prime ideal of $R$ of height $r$. There are $a_1,\dots,a_r\in\mathfrak{p}$ such that
   $\mathfrak{p}$ is minimal over $(a_1,\dots,a_r)$. For all such elements and for $0\leq i\leq r$ the prime ideal $\mathfrak{p}/(a_1,\dots,a_i)$
   of $R/(a_1,\dots,a_i)$ has the height $r-i$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-nakayama` elements of $\mathfrak{m}$ generate $\mathfrak{m}$ if and only if their classes generate the vector space
$\mathfrak{m}/\mathfrak{m}^2$ over $\kappa$. This gives the first claim. The ideal $\mathfrak{m}$ is $\mathfrak{m}$-primary, so the inequality
follows from {prf:ref}`thm-dimension-theorem`.

(2) The ring $R_{\mathfrak{p}}$ is a Noetherian local ring of dimension $r$ ({prf:ref}`thm-localisation-at-a-prime` and
{prf:ref}`cor-noetherian-permanence`); in particular $r$ is finite. A system of parameters of $R_{\mathfrak{p}}$ consists of elements
$a_i/s_i$ with $a_i\in\mathfrak{p}$ and $s_i\in R\setminus\mathfrak{p}$, and the elements $a_i/1$ generate the same ideal of $R_{\mathfrak{p}}$.
This ideal is contained in only one prime ideal of $R_{\mathfrak{p}}$. So $\mathfrak{p}$ is minimal over $(a_1,\dots,a_r)$ by
{prf:ref}`thm-primes-of-a-localisation`(3). If this holds for elements $a_1,\dots,a_r$ of $\mathfrak{p}$, then $a_1/1,\dots,a_r/1$ is a system
of parameters of $R_{\mathfrak{p}}$ ({prf:ref}`lem-quotients-of-finite-length`). The localisation of $R/(a_1,\dots,a_i)$ at
$\mathfrak{p}/(a_1,\dots,a_i)$ is $R_{\mathfrak{p}}/(a_1/1,\dots,a_i/1)$ ({prf:ref}`thm-exactness-of-module-localisation`), and its dimension
is $r-i$ by {prf:ref}`prop-quotients-by-elements-of-the-maximal-ideal`(1).
:::

:::{prf:definition} Regular local rings
:label: def-regular-local-ring

The Noetherian local ring $A$ is *regular* if $\dim_{\kappa}(\mathfrak{m}/\mathfrak{m}^2)=\dim A$, that is, if $\mathfrak{m}$ is generated
by a system of parameters of $A$.
:::

(sec-fibres-power-series-and-completions)=
## Fibres, power series, and completions

:::{prf:theorem} Dimension of the closed fibre
:label: thm-dimension-of-the-closed-fibre

Let $\varphi\colon A\to B$ be a local homomorphism of Noetherian local rings.

1. We have $\dim B\leq\dim A+\dim(B/\mathfrak{m}B)$.
1. If $B$ is flat over $A$, then $\dim B=\dim A+\dim(B/\mathfrak{m}B)$.
1. Let $\psi\colon R\to R'$ be a homomorphism of Noetherian rings, $\mathfrak{P}$ a prime ideal of $R'$, and
   $\mathfrak{p}=\psi^{-1}(\mathfrak{P})$. Then
   $\operatorname{ht}\mathfrak{P}\leq\operatorname{ht}\mathfrak{p}+\dim(R'_{\mathfrak{P}}/\mathfrak{p}R'_{\mathfrak{P}})$, with equality if $R'$
   is flat over $R$.
:::

:::{prf:proof}
(1) Let $\mathfrak{n}$ be the maximal ideal of $B$. Let $x_1,\dots,x_r$ be a system of parameters of $A$, and let $y_1,\dots,y_s\in\mathfrak{n}$
be elements whose classes are a system of parameters of $B/\mathfrak{m}B$. By {prf:ref}`lem-quotients-of-finite-length` there are $a,b\geq1$
with $\mathfrak{n}^a\subseteq\mathfrak{m}B+(y_1,\dots,y_s)$ and $\mathfrak{m}^b\subseteq(x_1,\dots,x_r)$. So
$\mathfrak{n}^{ab}\subseteq\mathfrak{m}^bB+(y_1,\dots,y_s)\subseteq(\varphi(x_1),\dots,\varphi(x_r),y_1,\dots,y_s)$, and $\dim B\leq r+s$ by
{prf:ref}`thm-dimension-theorem`.

(2) *Going down.* Let $\mathfrak{p}'\subseteq\mathfrak{p}$ be prime ideals of $A$ and $\mathfrak{P}$ a prime ideal of $B$ with
$\varphi^{-1}(\mathfrak{P})=\mathfrak{p}$. We show that there is a prime ideal $\mathfrak{P}'\subseteq\mathfrak{P}$ of $B$ with
$\varphi^{-1}(\mathfrak{P}')=\mathfrak{p}'$. The local ring $B_{\mathfrak{P}}$ is flat over $B$, so it is flat over $A$. For
$A_{\mathfrak{p}}$-modules $N$ we have $N\otimes_{A_{\mathfrak{p}}}B_{\mathfrak{P}}=N\otimes_AB_{\mathfrak{P}}$, so $B_{\mathfrak{P}}$ is also
flat over $A_{\mathfrak{p}}$. The homomorphism $A_{\mathfrak{p}}\to B_{\mathfrak{P}}$ is local. So it is faithfully flat
({prf:ref}`cor-flat-local-hom-faithfully-flat`), and every prime ideal of $A_{\mathfrak{p}}$ is the preimage of a prime ideal of
$B_{\mathfrak{P}}$ ({prf:ref}`thm-faithfully-flat-spectrum`). For the prime ideal $\mathfrak{p}'A_{\mathfrak{p}}$ this is the claim.

Now let $\mathfrak{m}=\mathfrak{p}_0\supsetneq\mathfrak{p}_1\supsetneq\dots\supsetneq\mathfrak{p}_r$ be a chain of prime ideals of $A$ with
$r=\dim A$, and let $\mathfrak{P}_0\supsetneq\dots\supsetneq\mathfrak{P}_s$ be a chain of prime ideals of $B$ that contain $\mathfrak{m}B$, with
$s=\dim(B/\mathfrak{m}B)$. Then $\varphi^{-1}(\mathfrak{P}_s)=\mathfrak{m}$, because this is a prime ideal that contains $\mathfrak{m}$. By going
down we get prime ideals $\mathfrak{P}_s\supseteq\mathfrak{P}_{s+1}\supseteq\dots\supseteq\mathfrak{P}_{s+r}$ with
$\varphi^{-1}(\mathfrak{P}_{s+i})=\mathfrak{p}_i$. They are different from each other, so $\dim B\geq r+s$.

(3) We apply items (1) and (2) to the local homomorphism $R_{\mathfrak{p}}\to R'_{\mathfrak{P}}$, which is flat if $R'$ is flat over $R$, as in
the proof of item (2). By {prf:ref}`thm-localisation-at-a-prime` the dimensions of $R_{\mathfrak{p}}$ and $R'_{\mathfrak{P}}$ are the heights
of $\mathfrak{p}$ and $\mathfrak{P}$.
:::

:::{prf:lemma} Rings of power series and completions are Noetherian
:label: lem-noetherian-power-series-rings

Let $R$ be a Noetherian ring.

1. The ring $R[[X_1,\dots,X_n]]$ of formal power series is Noetherian for every $n\geq0$.
1. For every ideal $I$ of $R$ the $I$-adic completion of $R$ is a Noetherian ring.
:::

:::{prf:proof}
(1) Since $R[[X_1,\dots,X_n]]\cong R[[X_1,\dots,X_{n-1}]][[X_n]]$, it is enough to consider $n=1$. Let $J$ be an ideal of $R[[X]]$. For $i\geq0$
let $J_i$ be the set of the $a\in R$ for which $J$ contains a power series of the form $aX^i+(\text{terms of higher degree})$. These are ideals
of $R$ with $J_i\subseteq J_{i+1}$. So there is $s$ with $J_i=J_s$ for all $i\geq s$. For $0\leq i\leq s$ let $a_{i1},\dots,a_{im}$ generate
$J_i$, with the same $m$ for all $i$, and choose $f_{ij}\in J$ of the form $a_{ij}X^i+(\text{terms of higher degree})$. We claim that the
$f_{ij}$ generate $J$. Let $f\in J$. We subtract a linear combination of the $f_{0j}$ with coefficients in $R$ from $f$, then a linear
combination of the $f_{1j}$ from the result, and so on up to the $f_{s-1,j}$. This gives $g=\sum_{i<s,\,j}c_{ij}f_{ij}$ with $c_{ij}\in R$ and
$f-g\in J\cap X^sR[[X]]$. The coefficient of $X^s$ in $f-g$ is in $J_s$. So
there are $b_{0j}\in R$ with $f-g-\sum_jb_{0j}f_{sj}\in J\cap X^{s+1}R[[X]]$. Since $J_{s+1}=J_s$, there are $b_{1j}\in R$ with
$f-g-\sum_j(b_{0j}+b_{1j}X)f_{sj}\in J\cap X^{s+2}R[[X]]$. We continue in this way and get
$f=g+\sum_j\bigl(\sum_{\nu\geq0}b_{\nu j}X^{\nu}\bigr)f_{sj}$.

(2) Let $I=(a_1,\dots,a_r)$. The elements of the completion $\widehat{R}$ are the sequences $(u_n)$ with $u_n\in R/I^n$ such that $u_{n+1}$ is
mapped to $u_n$. A power series $F\in R[[X_1,\dots,X_r]]$ is a sum $\sum_{i\geq0}F_i$ of homogeneous polynomials $F_i$ of degree $i$. We assign
to $F$ the sequence of the classes $u_n$ of $\sum_{i<n}F_i(a_1,\dots,a_r)$ in $R/I^n$. This is a homomorphism of rings
$R[[X_1,\dots,X_r]]\to\widehat{R}$, because $F_i(a_1,\dots,a_r)\in I^i$. It is surjective. Indeed, let $(u_n)\in\widehat{R}$, and let $b_n\in R$
be representatives of the $u_n$, with $b_0=0$. Then $b_{n+1}-b_n\in I^n$, and this ideal is generated by the monomials of degree $n$ in
$a_1,\dots,a_r$. So $b_{n+1}-b_n=F_n(a_1,\dots,a_r)$ for a homogeneous polynomial $F_n$ of degree $n$ with coefficients in $R$, and $\sum_nF_n$
is mapped to $(u_n)$. Hence $\widehat{R}$ is a quotient of a Noetherian ring.
:::

:::{prf:corollary} Polynomial rings and rings of power series
:label: cor-dimension-of-polynomial-and-power-series-rings

Let $R\neq0$ be a Noetherian ring and $n\geq0$. Then
$$
\dim R[X_1,\dots,X_n]=\dim R[[X_1,\dots,X_n]]=\dim R+n,
$$
where all three are $\infty$ if $\dim R=\infty$.
:::

:::{prf:proof}
Both rings are Noetherian ({prf:ref}`cor-noetherian-permanence` and {prf:ref}`lem-noetherian-power-series-rings`(1)), so by induction it is
enough to consider $n=1$. If $\mathfrak{p}$ is a prime ideal of $R$, let $\mathfrak{p}[X]$ and $\mathfrak{p}[[X]]$ be the sets of the polynomials
and of the power series with coefficients in $\mathfrak{p}$. They are prime ideals, since the quotient rings are the integral domains
$(R/\mathfrak{p})[X]$ and $(R/\mathfrak{p})[[X]]$. A chain $\mathfrak{p}_0\subsetneq\dots\subsetneq\mathfrak{p}_r$ of prime ideals of $R$ gives
the chain $\mathfrak{p}_0[X]\subsetneq\dots\subsetneq\mathfrak{p}_r[X]\subsetneq\mathfrak{p}_r[X]+(X)$ of length $r+1$, and in the same way a
chain in $R[[X]]$. So both dimensions are at least $\dim R+1$. For the other inequality it is enough to bound the heights of the maximal ideals
({prf:ref}`prop-ring-krull-dimension-supremum-heights`).

Let $\mathfrak{P}$ be a prime ideal of $R[X]$, and let $\mathfrak{p}=\mathfrak{P}\cap R$. The ring
$R[X]_{\mathfrak{P}}/\mathfrak{p}R[X]_{\mathfrak{P}}$ is a localisation of $(R/\mathfrak{p})[X]$ at a prime ideal that contains no nonzero
element of $R/\mathfrak{p}$. So it is also a localisation of the polynomial ring in $X$ over the field of fractions of $R/\mathfrak{p}$. This is
a principal ideal domain, and the dimension of the localisation is at most $1$. So
$\operatorname{ht}\mathfrak{P}\leq\operatorname{ht}\mathfrak{p}+1\leq\dim R+1$ by {prf:ref}`thm-dimension-of-the-closed-fibre`(3).

Let $\mathfrak{P}$ be a maximal ideal of $R[[X]]$. If $X\notin\mathfrak{P}$, then there is $f\in R[[X]]$ with $1-Xf\in\mathfrak{P}$. But $1-Xf$
is invertible with the inverse $\sum_{i\geq0}(Xf)^i$, a contradiction. So $X\in\mathfrak{P}$, and $\mathfrak{p}=\mathfrak{P}/(X)$ is a maximal
ideal of $R[[X]]/(X)=R$. The quotient of the local ring $R[[X]]_{\mathfrak{P}}$ by the class of $X$ is $R_{\mathfrak{p}}$. So
$\operatorname{ht}\mathfrak{P}\leq\dim R_{\mathfrak{p}}+1\leq\dim R+1$ by {prf:ref}`prop-quotients-by-elements-of-the-maximal-ideal`(1).
:::

:::{prf:proposition} Dimension of the completion
:label: prop-dimension-of-the-completion

Let $\widehat{A}$ be the $\mathfrak{m}$-adic completion of $A$. It is a Noetherian local ring with the maximal ideal $\mathfrak{m}\widehat{A}$.
The rings $A$ and $\widehat{A}$ have the same Hilbert–Samuel function and the same dimension. Let $d=\dim A$. Elements $x_1,\dots,x_d$ of
$\mathfrak{m}$ are a system of parameters of $A$ if and only if their images in $\widehat{A}$ are a system of parameters of $\widehat{A}$.
:::

:::{prf:proof}
The first claim is {prf:ref}`prop-adic-completion-local-ring` with {prf:ref}`lem-noetherian-power-series-rings`(2). By
{prf:ref}`thm-adic-completion-finitely-generated-ideal` the projection $\widehat{A}\to A/\mathfrak{m}^n$ has the kernel
$\mathfrak{m}^n\widehat{A}$, and it is surjective. So $\widehat{A}/\mathfrak{m}^n\widehat{A}\cong A/\mathfrak{m}^n$, and this module has the same
submodules over $A$ and over $\widehat{A}$. Hence $\chi_A^{\mathfrak{m}}=\chi_{\widehat{A}}^{\mathfrak{m}\widehat{A}}$, and
$\dim A=\dim\widehat{A}$ by {prf:ref}`thm-dimension-theorem`. If $\mathfrak{m}^s\subseteq(x_1,\dots,x_d)A$, then
$\mathfrak{m}^s\widehat{A}\subseteq(x_1,\dots,x_d)\widehat{A}$. The converse holds because $\widehat{A}$ is faithfully flat over $A$
({prf:ref}`cor-noetherian-local-completion-faithfully-flat`), so that the ideals $\mathfrak{m}^s$ and $(x_1,\dots,x_d)A$ are the preimages
of the ideals that they generate in $\widehat{A}$ ({prf:ref}`prop-faithfully-flat-ideal-contraction`). With
{prf:ref}`lem-quotients-of-finite-length` this gives the last claim.
:::

(sec-multiplicities-of-local-rings)=
## Multiplicities

:::{prf:definition} Multiplicity
:label: def-multiplicity-of-an-ideal

Let $\mathfrak{q}$ be an $\mathfrak{m}$-primary ideal of $A$, and let $d=\dim A$. The *multiplicity* of $\mathfrak{q}$ on $M$ is
$$
e(\mathfrak{q},M)=\lim_{n\to\infty}\frac{d!}{n^d}\,\ell(M/\mathfrak{q}^{n+1}M).
$$
We write $e(\mathfrak{q})=e(\mathfrak{q},A)$, and $e(A)=e(\mathfrak{m},A)$ is the *multiplicity* of the local ring $A$.
:::

By {prf:ref}`thm-dimension-theorem` the polynomial $P_M^{\mathfrak{q}}$ has the degree $\dim M\leq d$, if $M\neq0$. So the limit exists and is
$d!$ times the coefficient of $t^d$ in $P_M^{\mathfrak{q}}$. It is an integer by {prf:ref}`lem-numerical-polynomials`(1). It is positive if
$\dim M=d$, and it is $0$ if $\dim M<d$. By {prf:ref}`thm-hilbert-samuel-polynomial`(2) we have
$e(\mathfrak{q})=e(\operatorname{gr}_{\mathfrak{q}}(A))$, which is the degree of a graded ring.

:::{prf:proposition} Properties of the multiplicity
:label: prop-properties-of-the-multiplicity

Let $\mathfrak{q}$ be an $\mathfrak{m}$-primary ideal, and let $d=\dim A$.

1. If $0\to M'\to M\to M''\to0$ is an exact sequence of finitely generated modules, then
   $e(\mathfrak{q},M)=e(\mathfrak{q},M')+e(\mathfrak{q},M'')$.
1. There are only finitely many prime ideals $\mathfrak{p}$ of $A$ with $\dim(A/\mathfrak{p})=d$, and
   $$
   e(\mathfrak{q},M)=\sum_{\mathfrak{p}}\ell_{A_{\mathfrak{p}}}(M_{\mathfrak{p}})\,e(\mathfrak{q},A/\mathfrak{p}),
   $$
   where $\mathfrak{p}$ runs through these prime ideals.
1. If $\mathfrak{q}'\supseteq\mathfrak{q}$ is an $\mathfrak{m}$-primary ideal, then $e(\mathfrak{q}',M)\leq e(\mathfrak{q},M)$. For $s\geq1$
   we have $e(\mathfrak{q}^s,M)=s^de(\mathfrak{q},M)$.
1. If $\mathfrak{q}$ is generated by a system of parameters of $A$, then $e(\mathfrak{q},M)\leq\ell(M/\mathfrak{q}M)$.
:::

:::{prf:proof}
(1) If one of the modules is $0$, this is clear. Otherwise the coefficient of $t^d$ in $P_M^{\mathfrak{q}}-P_{M''}^{\mathfrak{q}}$ is the same as
in $P_{M'}^{\mathfrak{q}}$ by {prf:ref}`prop-hilbert-samuel-polynomials-and-exact-sequences`(1).

(2) A prime ideal $\mathfrak{p}$ with $\dim(A/\mathfrak{p})=d$ is a minimal prime ideal of $A$, so there are only finitely many
({prf:ref}`thm-finitely-many-minimal-primes`(2)). Let $0=M_0\subsetneq\dots\subsetneq M_n=M$ be a chain with
$M_i/M_{i-1}\cong A/\mathfrak{p}_i$ for prime ideals $\mathfrak{p}_i$ ({prf:ref}`thm-prime-filtration`). By item (1) the multiplicity
$e(\mathfrak{q},M)$ is the sum of the numbers $e(\mathfrak{q},A/\mathfrak{p}_i)$, and the summands with $\dim(A/\mathfrak{p}_i)<d$ are $0$. Let
$\mathfrak{p}$ be a prime ideal with $\dim(A/\mathfrak{p})=d$. Since $\mathfrak{p}$ is minimal, $(A/\mathfrak{p}_i)_{\mathfrak{p}}$ is $0$ if
$\mathfrak{p}_i\neq\mathfrak{p}$, and it is the residue field of $A_{\mathfrak{p}}$ if $\mathfrak{p}_i=\mathfrak{p}$. Localisation is exact
({prf:ref}`thm-exactness-of-module-localisation`). So $\ell_{A_{\mathfrak{p}}}(M_{\mathfrak{p}})$ is the number of the $i$ with
$\mathfrak{p}_i=\mathfrak{p}$.

(3) The first claim holds because $\mathfrak{q}^{n+1}M\subseteq\mathfrak{q}'^{\,n+1}M$. The second one follows from
$\chi_M^{\mathfrak{q}^s}(n)=\chi_M^{\mathfrak{q}}(s(n+1)-1)$.

(4) Let $\mathfrak{q}=(x_1,\dots,x_d)$. If $d=0$, then $\mathfrak{q}=0$, and both sides are $\ell(M)$. Let $d>0$. There are
$N_n=\binom{n+d-1}{d-1}$ monomials of degree $n$ in $x_1,\dots,x_d$. If they are $u_1,\dots,u_{N_n}$, then $(m_j)\mapsto\sum_ju_jm_j$ gives a
surjective map from $(M/\mathfrak{q}M)^{N_n}$ to $\mathfrak{q}^nM/\mathfrak{q}^{n+1}M$. So
$$
\ell(M/\mathfrak{q}^{n+1}M)\leq\ell(M/\mathfrak{q}M)\sum_{i=0}^nN_i=\ell(M/\mathfrak{q}M)\binom{n+d}{d},
$$
and the claim follows for $n\to\infty$.
:::

:::{prf:proposition} Multiplicity of a hypersurface
:label: prop-multiplicity-of-hypersurfaces

Let $k$ be a field and $r\geq1$. Let $B$ be the localisation of $k[X_1,\dots,X_r]$ at the maximal ideal $(X_1,\dots,X_r)$, or the ring
$k[[X_1,\dots,X_r]]$, and let $\mathfrak{n}=(X_1,\dots,X_r)$ be the maximal ideal of $B$.

1. The ring $\operatorname{gr}_{\mathfrak{n}}(B)$ is a polynomial ring over $k$ in the classes of $X_1,\dots,X_r$ in
   $\mathfrak{n}/\mathfrak{n}^2$. We have $\ell(B/\mathfrak{n}^{n+1})=\binom{n+r}{r}$ for all $n\geq0$, $\dim B=r$, and $e(B)=1$.
1. Let $f\in\mathfrak{n}^a$ and $f\notin\mathfrak{n}^{a+1}$, where $a\geq1$, and let $A=B/fB$. Then
   $$
   \ell(A/\mathfrak{m}^{n+1})=\binom{n+r}{r}-\binom{n-a+r}{r}
   $$
   for all $n\geq a$, $\dim A=r-1$, and $e(A)=a$.
:::

:::{prf:proof}
(1) Let $S=k[X_1,\dots,X_r]$, and let $S_n$ be the space of the homogeneous polynomials of degree $n$. In both cases
$B/\mathfrak{n}^{n+1}\cong S/(X_1,\dots,X_r)^{n+1}$. For the localisation this holds because the polynomials with a constant term different from
$0$ are invertible in $S/(X_1,\dots,X_r)^{n+1}$. So $\mathfrak{n}^n/\mathfrak{n}^{n+1}\cong S_n$, and these isomorphisms are compatible with the
multiplication. The length of $B/\mathfrak{n}^{n+1}$ is the number of the monomials of degree at most $n$, which is $\binom{n+r}{r}$. This is a
polynomial in $n$ of degree $r$ with the leading coefficient $1/r!$.

(2) Let $g\in B$ and $j\geq0$ with $g\in\mathfrak{n}^j$ and $g\notin\mathfrak{n}^{j+1}$. The product of the classes of $f$ in
$\mathfrak{n}^a/\mathfrak{n}^{a+1}$ and of $g$ in $\mathfrak{n}^j/\mathfrak{n}^{j+1}$ is not $0$, since $\operatorname{gr}_{\mathfrak{n}}(B)$ is
an integral domain. So $fg\notin\mathfrak{n}^{a+j+1}$. Hence $fg\in\mathfrak{n}^{n+1}$ implies $g\in\mathfrak{n}^{n+1-a}$ for all $g\in B$ and
$n\geq a$, and the converse is clear. So the multiplication by $f$ gives an injective map $B/\mathfrak{n}^{n+1-a}\to B/\mathfrak{n}^{n+1}$ with
the cokernel $B/(fB+\mathfrak{n}^{n+1})=A/\mathfrak{m}^{n+1}$. This gives the formula for the length. As a polynomial in $n$ it has the degree
$r-1$ and the leading coefficient $a/(r-1)!$. So $\dim A=r-1$ by {prf:ref}`thm-dimension-theorem`, and $e(A)=a$.
:::

:::{prf:example} Parameters, multiplicities, and fibres
:label: ex-parameters-and-multiplicities

Let $k$ be a field.

1. Let $A=k[X,Y]_{(X,Y)}/(Y^2-X^3)$, and let $x$ and $y$ be the classes of $X$ and $Y$. By
   {prf:ref}`prop-multiplicity-of-hypersurfaces`(2) we have $\dim A=1$, $e(A)=2$, and
   $\ell(A/\mathfrak{m}^{n+1})=\binom{n+2}{2}-\binom{n}{2}=2n+1$ for $n\geq2$; this is also true for $n=0$ and $n=1$. The ring $A$ is an integral
   domain, because $Y^2-X^3$ is irreducible. Each of the elements $x$ and $y$ is a system of parameters, with $\ell(A/xA)=2$ and $\ell(A/yA)=3$.
   The multiplication by $x$ gives isomorphisms $A/xA\cong x^iA/x^{i+1}A$. So $\ell(A/x^{n+1}A)=2(n+1)$, and $e(xA)=2$. In the same way $e(yA)=3$.
   So equality holds in {prf:ref}`prop-properties-of-the-multiplicity`(4) for $M=A$ and both ideals.
1. Let $A$ be the localisation of $k[X,Y,Z]/(XZ,YZ)$ at the ideal that is generated by the classes $x,y,z$ of the variables. The minimal prime
   ideals of $A$ are $(z)$ and $(x,y)$, with quotient rings of dimensions $2$ and $1$. So $\dim A=2$. The element $z$ is in the minimal prime
   ideal $(z)$, and $\dim(A/zA)=2$. The element $x$ is not in $(z)$, so $\dim(A/xA)=1$, although $xz=0$. The elements $y$ and $x+z$ are a system
   of parameters, because $x^2=x(x+z)$ and $z^2=z(x+z)$, so that $(y,x+z)$ contains $\mathfrak{m}^2$. By
   {prf:ref}`prop-properties-of-the-multiplicity`(2) only the prime ideal $\mathfrak{p}=(z)$ contributes to $e(A)$. Since
   $A_{\mathfrak{p}}$ is a field and $A/\mathfrak{p}\cong k[X,Y]_{(X,Y)}$, we get $e(A)=1$. But $A$ is not regular
   ({prf:ref}`def-regular-local-ring`), since $\dim_k(\mathfrak{m}/\mathfrak{m}^2)=3$.
1. The inequality in {prf:ref}`thm-dimension-of-the-closed-fibre`(1) can be strict. Let $A=k[X,Y]_{(X,Y)}$ and $B=k[X,Z]_{(X,Z)}$, and let
   $A\to B$ be the local homomorphism of $k$-algebras with $X\mapsto X$ and $Y\mapsto XZ$. Then $\mathfrak{m}B=XB$, and
   $B/\mathfrak{m}B\cong k[Z]_{(Z)}$ has dimension $1$. So $\dim A+\dim(B/\mathfrak{m}B)=3$, but $\dim B=2$. In particular $B$ is not flat over
   $A$.
:::

% history

Matsumura attributes the dimension theory of Noetherian rings to Krull, with the notion of a
regular local ring and the methods of localisation and completion (Introduction, pp. ix–x, and p.
92 of {cite}`Matsumura1986`). In an article of 1938 on the dimension theory of local rings Krull
proved again a result of an earlier work of his: the height of $\mathfrak{m}$ is finite, and it is at most
$r$ if $r$ elements generate an $\mathfrak{m}$-primary ideal (Satz 7, p. 210 of
{cite}`Krull1938`). To an ideal of $A$ he assigned the ideal of the initial forms of its elements
in a polynomial ring over the residue field, and he proved that both ideals have the same
dimension (p. 205, and Satz 8, p. 210 of {cite}`Krull1938`). For the ideal $0$ the quotient by the
ideal of the initial forms is the associated graded ring $\operatorname{gr}_{\mathfrak{m}}(A)$ (p.
97 of {cite}`Matsumura1986`). Krull proved the height theorem by an induction on the number of the
generators, without the Hilbert–Samuel function (p. 100 of {cite}`Matsumura1986`).

In 1943 Chevalley studied Noetherian local rings that contain an infinite field over which the
residue field is finite. He defined the dimension as the least number of generators of an
$\mathfrak{m}$-primary ideal, called such generators a system of parameters, and proved that the
completion has the same dimension (Section III, Definition 2 and Proposition 2, p. 701 of
{cite}`Chevalley1943`). He called the ring regular if $\mathfrak{m}$ is generated by a system of
parameters (Section III, Definition 3, p. 704 of {cite}`Chevalley1943`). For complete rings
without zero divisors he defined the multiplicity with respect to a system of parameters (Section
IV, Theorem 2 and Definition 1, pp. 706–707 of {cite}`Chevalley1943`).

According to Matsumura, Chevalley initiated the theory of the multiplicities of local rings in the
1940s and applied it to the intersection of algebraic varieties, and Samuel simplified it in 1951
with a definition of the multiplicity by the function $\ell(A/\mathfrak{q}^{n+1})$ (p. x, p. 92,
and p. 97 of {cite}`Matsumura1986`). Samuel had announced his results in notes of 1947 and 1949
(Bibliographie, p. 204 of {cite}`Samuel1951Multiplicite`). He extended the theorem of Hilbert to
homogeneous ideals in polynomial rings over Artinian rings, and he deduced that
$\ell(A/\mathfrak{q}^n)$ is a polynomial in $n$ for large $n$ (Chapitre I, Théorèmes 8 and 9, pp.
173–177 of {cite}`Samuel1951Multiplicite`). He defined the dimension of $A$ as the degree of this
polynomial and the multiplicity of $\mathfrak{q}$ by its leading coefficient (Chapitre II,
Sections 1 and 2, pp. 180 and 186 of {cite}`Samuel1951Multiplicite`). He proved that this
dimension is the least number of generators of an $\mathfrak{m}$-primary ideal, which was
Chevalley's definition. The name system of parameters he took from Chevalley, and the equality
with the length of the chains of prime ideals he attributed to Krull (Chapitre II, Théorèmes 1 and
3, pp. 180 and 183–184 of {cite}`Samuel1951Multiplicite`).

The proof of {prf:ref}`thm-dimension-theorem` with this function, from which the height theorem
follows as a corollary, is the method of Grothendieck's *Éléments de géométrie algébrique* (p. 92
of {cite}`Matsumura1986`).

The same method is used in the book of Atiyah and Macdonald, who state the theorem for the ring
(Theorem 11.14, p. 121 of {cite}`AtiyahMacdonald1969`), and by Greuel and Pfister, who compute the
Hilbert–Samuel function with standard bases for local orderings (Sections 5.5 and 5.6, pp. 334–343
of {cite}`GreuelPfister2008`). Matsumura proves {prf:ref}`thm-dimension-theorem` for finitely
generated modules (Theorem 13.4, pp. 98–100 of {cite}`Matsumura1986`), and he derives the
inequality for the closed fibre from systems of parameters (Theorem 15.1, p. 116 of
{cite}`Matsumura1986`). In Liu's book the dimension of a quotient by one element is derived from
the height theorem (Theorem 2.5.15, p. 72 of {cite}`Liu2002`).

% formalisation-note

The formalisation links on this page point to files of Mathlib and Tau Ceti. In Mathlib, the directory `Mathlib/RingTheory`
contains `KrullDimension/Regular.lean` (by Nailin Guan and Yongle Hu), on the dimension of quotients of modules;
`Ideal/KrullsHeightTheorem.lean` (by Wanyi He, Jiedong Jiang, Christian Merten, Jingting Wang, Andrew Yang, and Shouxin Zhang), on
numbers of generators and on the heights in fibres; `Ideal/Height.lean` (by the same authors except Christian Merten);
`Ideal/GoingDown.lean` (by Christian Merten, Yi Song, and Sihan Su), on flat algebras; `RegularLocalRing/Defs.lean` (by Nailin
Guan), on regular local rings; `KrullDimension/Polynomial.lean` (by Jingting Wang, Sihan Su, Yi Song, and Christian Merten), on
polynomial rings; `MvPowerSeries/Equiv.lean` (by Bingyu Xia and Wenrong Zou), on rings of power series; and `Support.lean` (by
Andrew Yang), on the support of modules. The file `Mathlib/Algebra/Module/SpanRankOperations.lean` (by Nailin Guan) is on least
numbers of generators.

The files by the Tau Ceti contributors are in the directory `TauCeti/RingTheory`: `HilbertSamuel.lean` in `LocalRing`, `Ideal`,
`MvPolynomial`, and `MvPowerSeries`, on the Hilbert–Samuel function; `Secant.lean` in `KrullDimension` and
`SystemOfParameters.lean` in `LocalRing`, on systems of parameters; `Regular.lean` and `PowerSeries.lean` in `KrullDimension`;
`Length.lean` and `Length/Support.lean`; `Regular/AssociatedGraded.lean`, on associated graded rings; and `Noetherian.lean` and
`LocalRing.lean` in `AdicCompletion`. The equality of the dimension and the degree of the Hilbert–Samuel polynomial, and the
multiplicity of a local ring, were not found in Mathlib or Tau Ceti at these commits.
