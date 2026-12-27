(sec-variance-and-covariance)=
# Variance and covariance

The variance of a random variable is the mean of the square of its distance from its expectation. It measures how far the values are
spread. The covariance of two random variables tells how the variance of their sum differs from the sum of their variances. If the
variables are independent, then the covariance is $0$, and the variances add up. So the mean of $n$ independent variables with the same
distribution has a variance that is $n$ times smaller, and by Chebyshev's inequality it is close to the expectation with high probability.

This page contains, as its main results, the theorem that the expectation of a product of independent random variables is the product of
the expectations ({prf:ref}`thm-expectation-of-independent-product`), the formula for the variance of a sum
({prf:ref}`thm-variance-of-sums`), and Chebyshev's inequality ({prf:ref}`thm-chebyshev-inequality`).

It also contains the expectation, identically distributed random variables, and densities ({prf:ref}`def-expectation` and
{prf:ref}`prop-expectation-from-distribution`); the definition of the variance and the covariance
({prf:ref}`def-variance-covariance`) and their rules ({prf:ref}`prop-rules-for-variance`); random variables that are
uncorrelated but not independent ({prf:ref}`ex-uncorrelated-not-independent`); and the largest variance of a random variable with
values in an interval ({prf:ref}`thm-variance-of-bounded-variables`).

**Conventions.** On this page $(\Omega,\mathcal{F},P)$ is a probability space, and random variables are defined on it if nothing
else is said. A real random variable $X$ is *square integrable* if $\int X^2\,dP<\infty$. Then it is integrable, since
$|X|\leq1+X^2$. Equations between random variables hold almost surely.

(sec-var-expectation)=
## Expectation

:::{prf:definition} Expectation and identically distributed variables
:label: def-expectation

Let $X$ be a real random variable that is integrable or has values in $[0,\infty]$. The *expectation* of $X$ is the number
$\mathbb{E}(X)=\int X\,dP$. For a random variable $X$ with values in a Banach space the expectation is defined in the same way, if $X$ is
integrable.

Random variables $X$ and $Y$ with values in the same measurable space $S$, possibly on different probability spaces, are *identically
distributed* if they have the same distribution. A random variable $X$ with values in $S$ has the *density* $f$ with respect to a
measure $\mu$ on $S$ if its distribution is the measure with the density $f$ with respect to $\mu$. A density of a real random variable is
a density with respect to Lebesgue measure, if nothing else is said.
:::

:::{prf:proposition} Expectation and distribution
:label: prop-expectation-from-distribution

Let $X$ be a random variable with values in a measurable space $S$ and with the distribution $\mu_X$, and let $h$ be a measurable function
$S\to[0,\infty]$ or a strongly measurable function from $S$ to a Banach space.

1. $h(X)$ is integrable if and only if $h$ is integrable for $\mu_X$, and $\mathbb{E}(h(X))=\int h\,d\mu_X$ if this holds or if
   $h\geq0$.
1. If $X$ has the density $f$ with respect to a measure $\mu$, then $\mathbb{E}(h(X))=\int hf\,d\mu$, where $h\geq0$, or one of the
   functions $h(X)$ and $hf$ is integrable, and then the other one is integrable too.
1. If $X$ and $Y$ are identically distributed, then so are $h(X)$ and $h(Y)$. If $h(X)$ is integrable, then $h(Y)$ is integrable, and
   $\mathbb{E}(h(X))=\mathbb{E}(h(Y))$.
:::

:::{prf:proof}
(1) The distribution $\mu_X$ is the image of $P$ under $X$, and this is the rule for integrals with respect to an image measure. (2) This
follows from (1) and the rule for integrals with respect to a measure with a density. (3) The distribution of $h(X)$ is the image of
$\mu_X$ under $h$, and the second claim follows from (1).
:::

:::{prf:theorem} Expectation of a product of independent variables
:label: thm-expectation-of-independent-product

1. Let $X$ and $Y$ be independent random variables with values in $[0,\infty]$. Then $\mathbb{E}(XY)=\mathbb{E}(X)\,\mathbb{E}(Y)$.
1. Let $X$ and $Y$ be independent integrable real random variables. Then $XY$ is integrable, and
   $\mathbb{E}(XY)=\mathbb{E}(X)\,\mathbb{E}(Y)$.
1. Let $X_1,\dots,X_n$ be independent integrable real random variables. Then $X_1\cdots X_n$ is integrable, and
   $\mathbb{E}(X_1\cdots X_n)=\mathbb{E}(X_1)\cdots\mathbb{E}(X_n)$.
1. Let $X$ and $Y$ be independent integrable random variables with values in the separable Banach spaces $E$ and $F$, and let
   $B\colon E\times F\to G$ be a bounded bilinear map to a Banach space. Then $B(X,Y)$ is integrable, and
   $\mathbb{E}(B(X,Y))=B(\mathbb{E}(X),\mathbb{E}(Y))$.
:::

:::{prf:proof}
Since $X$ and $Y$ are independent, the distribution of $(X,Y)$ is the product of the distributions $\mu_X$ and $\mu_Y$, by the uniqueness
of the product measure. So (1) follows from Tonelli's theorem:

$$
\mathbb{E}(XY)=\int\int xy\,d\mu_Y(y)\,d\mu_X(x)=\int x\,\mathbb{E}(Y)\,d\mu_X(x)=\mathbb{E}(X)\,\mathbb{E}(Y) .
$$

For (4) let $\|B(x,y)\|\leq C\|x\|\|y\|$. The function $\|B(X,Y)\|$ is integrable by (1) for $\|X\|$ and $\|Y\|$. By Fubini's theorem
$\mathbb{E}(B(X,Y))=\int\int B(x,y)\,d\mu_Y(y)\,d\mu_X(x)$, and bounded linear maps commute with integrals. So the inner integral is
$B(x,\mathbb{E}(Y))$, and the whole integral is $B(\mathbb{E}(X),\mathbb{E}(Y))$. The claim (2) is (4) for the multiplication of real
numbers, and (3) follows from (2) by induction, since $X_1\cdots X_{n-1}$ and $X_n$ are independent by
{prf:ref}`prop-independent-blocks`.
:::

(sec-var-variance)=
## Variance and covariance

:::{prf:definition} Variance, covariance, and moments
:label: def-variance-covariance

Let $X$ and $Y$ be square integrable real random variables. The *variance* of $X$ and the *covariance* of $X$ and $Y$ are the
numbers

$$
\operatorname{Var}(X)=\mathbb{E}\big((X-\mathbb{E}(X))^2\big),\qquad
\operatorname{Cov}(X,Y)=\mathbb{E}\big((X-\mathbb{E}(X))(Y-\mathbb{E}(Y))\big) .
$$

The variables are *uncorrelated* if $\operatorname{Cov}(X,Y)=0$. The *standard deviation* of $X$ is
$\sqrt{\operatorname{Var}(X)}$. If $X$ is integrable but not square integrable, then we put $\operatorname{Var}(X)=\infty$. For an integer
$p\geq1$ and a real random variable $X$ for which $|X|^p$ is integrable, the *moment* of order $p$ of $X$ is $\mathbb{E}(X^p)$, and
the *central moment* of order $p$ is $\mathbb{E}((X-\mathbb{E}(X))^p)$.
:::

The product $XY$ of square integrable random variables is integrable, since $2|XY|\leq X^2+Y^2$, and so is
$(X-\mathbb{E}(X))(Y-\mathbb{E}(Y))$. So the covariance is defined.

:::{prf:proposition} Rules for the variance and the covariance
:label: prop-rules-for-variance

Let $X$, $Y$, and $Z$ be square integrable real random variables, and let $a$ and $b$ be real numbers.

1. $\operatorname{Cov}(X,Y)=\mathbb{E}(XY)-\mathbb{E}(X)\,\mathbb{E}(Y)$, and
   $\operatorname{Var}(X)=\operatorname{Cov}(X,X)=\mathbb{E}(X^2)-\mathbb{E}(X)^2$.
1. $\operatorname{Cov}(X,Y)=\operatorname{Cov}(Y,X)$, $\operatorname{Cov}(aX+bY,Z)=a\operatorname{Cov}(X,Z)+b\operatorname{Cov}(Y,Z)$,
   and $\operatorname{Cov}(X+a,Y+b)=\operatorname{Cov}(X,Y)$. So $\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$.
1. $\operatorname{Var}(X)=0$ if and only if $X=\mathbb{E}(X)$ almost surely.
1. $\mathbb{E}((X-a)^2)=\operatorname{Var}(X)+(\mathbb{E}(X)-a)^2$. So $\mathbb{E}((X-a)^2)$ is smallest for $a=\mathbb{E}(X)$, and
   only there.
1. $\operatorname{Cov}(X,Y)^2\leq\operatorname{Var}(X)\operatorname{Var}(Y)$.
1. If $X$ and $Y$ are independent, then they are uncorrelated.
:::

:::{prf:proof}
Let $m=\mathbb{E}(X)$ and $n=\mathbb{E}(Y)$. (1) The expectation of $(X-m)(Y-n)=XY-nX-mY+mn$ is $\mathbb{E}(XY)-mn$. (2) The first
equation is clear. The variable $aX+bY$ minus its expectation is $a(X-m)+b(Y-n)$, which gives the second equation, and a constant drops
out when the expectation is subtracted. (3) A function with values in $[0,\infty)$ has integral $0$ if and only if it is $0$ almost
everywhere. (4) We have $(X-a)^2=(X-m)^2+2(m-a)(X-m)+(m-a)^2$, and the expectation of the middle term is $0$. (5) This is Hölder's
inequality with $p=q=2$ for $X-m$ and $Y-n$. (6) By {prf:ref}`thm-expectation-of-independent-product` $\mathbb{E}(XY)=mn$, and (1)
applies.
:::

:::{prf:example} Uncorrelated variables that are not independent
:label: ex-uncorrelated-not-independent

Let $X$ take the values $-1$, $0$, and $1$ with probability $\frac13$ each, and let $Y=X^2$. Then $\mathbb{E}(X)=0$ and
$\mathbb{E}(XY)=\mathbb{E}(X^3)=0$, so $\operatorname{Cov}(X,Y)=0$. But $X$ and $Y$ are not independent, since $P(X=0,\,Y=1)=0$ and
$P(X=0)\,P(Y=1)=\frac13\cdot\frac23$.
:::

:::{prf:theorem} Variance of a sum
:label: thm-variance-of-sums

Let $X_1,\dots,X_n$ be square integrable real random variables.

1. For all real numbers $t_1,\dots,t_n$

   $$
   \operatorname{Var}(t_1X_1+\dots+t_nX_n)=\sum_{i=1}^n\sum_{j=1}^nt_it_j\operatorname{Cov}(X_i,X_j) .
   $$

   So the symmetric matrix with the entries $\operatorname{Cov}(X_i,X_j)$ is positive semidefinite.
1. If $X_i$ and $X_j$ are uncorrelated for all $i\neq j$, in particular if they are independent for all $i\neq j$, then
   $\operatorname{Var}(X_1+\dots+X_n)=\operatorname{Var}(X_1)+\dots+\operatorname{Var}(X_n)$.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-rules-for-variance`(1) the variance of $S=\sum t_iX_i$ is $\operatorname{Cov}(S,S)$, and the covariance is
bilinear. The variance is not negative, which gives the second claim. (2) In (1) with $t_i=1$ only the terms with $i=j$ remain.
Independent variables are uncorrelated by {prf:ref}`prop-rules-for-variance`(6).
:::

(sec-var-inequalities)=
## Inequalities

:::{prf:theorem} Chebyshev's and Cantelli's inequalities
:label: thm-chebyshev-inequality

Let $X$ be a square integrable real random variable with the expectation $m$ and the variance $\sigma^2$, and let $a>0$. Then

$$
P(|X-m|\geq a)\leq\frac{\sigma^2}{a^2}\qquad\text{and}\qquad P(X-m\geq a)\leq\frac{\sigma^2}{\sigma^2+a^2} .
$$
:::

:::{prf:proof}
Markov's inequality for $(X-m)^2$ and the number $a^2$ gives the first claim. Let $t\geq0$. If $X-m\geq a$, then $(X-m+t)^2\geq(a+t)^2$.
The expectation of $(X-m+t)^2$ is $\sigma^2+t^2$, so by Markov's inequality

$$
P(X-m\geq a)\leq\frac{\sigma^2+t^2}{(a+t)^2} .
$$

For $t=\sigma^2/a$ the numerator is $\sigma^2(a^2+\sigma^2)/a^2$ and the denominator is $(a^2+\sigma^2)^2/a^2$.
:::

:::{prf:corollary} Means of uncorrelated variables
:label: cor-means-of-uncorrelated-variables

Let $X_1,\dots,X_n$ be real random variables with the same expectation $m$ and with variances of at most $c$, and let $X_i$ and $X_j$ be
uncorrelated for all $i\neq j$. Then the mean $M=\frac1n(X_1+\dots+X_n)$ has the expectation $m$ and a variance of at most $\frac cn$, and
$P(|M-m|\geq a)\leq\frac{c}{na^2}$ for every $a>0$.
:::

:::{prf:proof}
By {prf:ref}`thm-variance-of-sums`(2) the variance of the sum is at most $nc$, so the variance of $M$ is at most $nc/n^2$. Chebyshev's
inequality gives the last claim.
:::

:::{prf:theorem} Variance of a bounded random variable
:label: thm-variance-of-bounded-variables

Let $a\leq b$ be real numbers, and let $X$ be a random variable with $a\leq X\leq b$ almost surely. Then

$$
\operatorname{Var}(X)\leq(b-\mathbb{E}(X))(\mathbb{E}(X)-a)\leq\frac{(b-a)^2}{4} .
$$

The first inequality is an equality if and only if $X\in\{a,b\}$ almost surely. Both are equalities if and only if, in addition, $a=b$ or
$P(X=a)=P(X=b)=\frac12$.
:::

:::{prf:proof}
Let $m=\mathbb{E}(X)$. The variable $(b-X)(X-a)$ is not negative, and its expectation is

$$
-\mathbb{E}(X^2)+(a+b)m-ab=(b-m)(m-a)-\operatorname{Var}(X) .
$$

This gives the first inequality, with equality if and only if $(b-X)(X-a)=0$ almost surely. The second one follows from

$$
(b-m)(m-a)=\frac{(b-a)^2}{4}-\Big(m-\frac{a+b}{2}\Big)^2,
$$

with equality if and only if $m=\frac{a+b}2$. If $X\in\{a,b\}$ almost surely and $a<b$, then $m=a+(b-a)P(X=b)$, which is $\frac{a+b}2$ if
and only if $P(X=b)=\frac12$.
:::

% history

Bienaymé proved in 1853 that the mean of the squares of the deviations adds up for sums of independent quantities, and that it is the mean
of the squares minus the square of the mean (pp. 166–167 of {cite}`Bienayme1867`). From this Bienaymé derived that the mean of many
observations differs from its expectation by more than a given amount only with a small probability, whatever the distribution is
(pp. 171–172 of {cite}`Bienayme1867`). We have read this paper in the reprint of 1867. It is followed in the same volume by the French
translation of a paper by Chebyshev, which states and proves the inequality for the sum of several quantities with finitely many values
(p. 177 of {cite}`Tchebychef1867`). Chebyshev deduces that the mean of $N$ quantities, whose expectations and whose expectations of the squares
are bounded, approaches the mean of the expectations for growing $N$, and obtains Bernoulli's theorem as a special case
(pp. 183–184 of {cite}`Tchebychef1867`). Kallenberg reports on the development of this weak law of large numbers from Bernoulli to Markov
(p. 856 of {cite}`Kallenberg2021`). The one-sided inequality in {prf:ref}`thm-chebyshev-inequality` is called Cantelli's inequality by
Billingsley (Problem 5.5, p. 81 of {cite}`Billingsley1995`). Hoeffding remarks that it has been attributed to various authors, and that
Chebyshev seems to have been the first to announce an inequality that implies it (p. 13 of {cite}`Hoeffding1963`).

Popoviciu proved in 1935 that an interval that contains all roots of a polynomial of degree $n$ with only real roots has at least the
length $\frac2n\sqrt\Delta$, where $\Delta=(n-1)a_1^2-2na_2$ for the polynomial $x^n+a_1x^{n-1}+a_2x^{n-2}+\dotsb$, and determined the
exact bound for odd $n$ too (p. 132 of {cite}`Popoviciu1935Racines`). Since $\Delta/n^2$ is the variance of a root that is chosen with equal
probabilities, this is the bound $\frac{(b-a)^2}4$ in {prf:ref}`thm-variance-of-bounded-variables` for such variables. The stronger
bound $(b-\mathbb{E}(X))(\mathbb{E}(X)-a)$ is due to Bhatia and Davis {cite:p}`BhatiaDavis2000`, which we have not read for this page; it is
stated with this credit by Hössjer and Sjölander ((5), p. 4 of {cite}`HoessjerSjoelander2021`), who extend it to covariances.

The text follows Billingsley (Sections 5 and 21 of {cite}`Billingsley1995`) and Mathlib.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/Probability`: the files
`Moments/Variance.lean` (by Sébastien Gouëzel and Kexing Ying), `Moments/Covariance.lean` (by Rémy Degenne and Etienne
Marion), `IdentDistrib.lean` (by Sébastien Gouëzel), `HasLaw.lean` (by Etienne Marion), `Density.lean` (by
Kexing Ying), `Independence/Integration.lean` (by Martin Zinkevich, Vincent Beffara, and Etienne Marion), and
`Independence/Integrable.lean` (by Sébastien Gouëzel).
