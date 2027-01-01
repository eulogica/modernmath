(sec-entropy-signed-poisson-sums)=
# Entropy of signed Poisson sums

A signed Poisson sum is a random sum of fixed vectors in which every vector occurs a random number of times: the numbers of occurrences are
independent and have Poisson distributions, and every occurrence has a random sign. For example, let the vectors be the standard basis
vectors of $\mathbb{R}^n$, each with the expected number $1$ of occurrences. Then the coordinates of the sum are independent, each of them
is the difference of two independent Poisson variables with the parameter $\frac12$, the expected squared length of the sum is $n$, and its
Shannon entropy lies between $\frac n{60}$ and $\frac{3n}2$. The general theorem of this page bounds the entropy from below. Suppose that a
linear map sends the sum to a random vector with a large expected squared length, that the images of the single vectors are short, and that
no direction of the image has a large variance. Then the entropy of the sum is large. The linear map can be chosen after the vectors and the
expected numbers of their occurrences are known. For vectors of coefficients of integer relations, the theorem gives a restriction on the
relations that can hold among elements most of which are independent up to a given height.

This page contains, as its main results, the estimate of a discrete random vector that is observed with Gaussian noise, with a mean squared
error of at most eight times the entropy of the vector ({prf:ref}`prop-discrete-vector-in-gaussian-noise`); the lower bound for the entropy
of a signed Poisson sum by the second moments of its linear images ({prf:ref}`thm-entropy-signed-poisson-sum`); a lower bound by the
eigenvalues of the covariance matrix, each of them cut off at a given level ({prf:ref}`cor-truncated-covariance-entropy`); and a bound for
the eigenvalues of the matrices $\sum_et_ex_ex_e^{\mathsf T}$ that are formed from integer relations $x_e$ with small coefficients
({prf:ref}`cor-spectrum-relation-covariance`).

It also contains the definition of a signed Poisson sum ({prf:ref}`def-signed-poisson-sum`) and its first properties
({prf:ref}`prop-signed-poisson-sums`); an identity for the insertion of one more occurrence into a Poisson variable
({prf:ref}`lem-poisson-insertion-identity`); the formula for the translation of a standard Gaussian vector
({prf:ref}`lem-translation-of-a-gaussian-vector`); examples which show that the hypotheses of the theorem cannot be left out
({prf:ref}`ex-entropy-of-signed-poisson-sums`); and an upper bound for the entropy of a random integer relation
({prf:ref}`lem-entropy-of-random-relations`).

**Conventions.** Logarithms are natural, and $H(X)$ is the entropy of a discrete random variable $X$ ({prf:ref}`def-shannon-entropy`). The
set $\mathbb{N}$ contains $0$, and $0\cdot\infty=0$. For a finite set $I$ the elements of $\mathbb{R}^I$ are columns, $\langle
x,y\rangle=\sum_{i\in I}x_iy_i$ is the inner product, and $|x|=\langle x,x\rangle^{1/2}$ is the norm. So $xy^{\mathsf T}$ is the matrix with
the entries $x_iy_j$. A linear map $\mathbb{R}^I\to\mathbb{R}^J$ is identified with its matrix. The space $\mathbb{R}^d$ is $\mathbb{R}^I$
for $I=\{1,\dots,d\}$. A random vector is a random variable with values in one of these spaces with its Borel $\sigma$-algebra, and it is
integrated coordinate by coordinate. A random vector $X$ is square integrable if $|X|^2$ is integrable. The *covariance matrix* of a square
integrable random vector $X$ is the matrix with the entries $\operatorname{Cov}(X_i,X_j)$. A *standard Gaussian vector* in $\mathbb{R}^d$,
where $d\geq1$, is a random vector with the distribution $N(0,I_d)$ of {prf:ref}`thm-multivariate-normal-distributions`, where $I_d$ is the
unit matrix. For a real number $a$ we put $\cosh a=\frac12(e^a+e^{-a})$ and $\sinh a=\frac12(e^a-e^{-a})$.

(sec-signed-poisson-sums)=
## Signed Poisson sums

:::{prf:definition} Signed Poisson sums
:label: def-signed-poisson-sum

Let $I$ be a finite set, let $(x_e)_{e\in\mathcal{E}}$ be a finite family of vectors in $\mathbb{R}^I$, and let $(t_e)_{e\in\mathcal{E}}$ be
a family of real numbers $t_e\geq0$. Let $N_e$, for $e\in\mathcal{E}$, and $\varepsilon_{e,k}$, for $e\in\mathcal{E}$ and $k\geq1$, be
independent random variables on a probability space such that $N_e$ has the Poisson distribution with the parameter $t_e$ and
$P(\varepsilon_{e,k}=1)=P(\varepsilon_{e,k}=-1)=\frac12$. A random variable $Y$ with values in $\mathbb{R}^I$, possibly on another
probability space, is a *signed Poisson sum* of the vectors $x_e$ with the *rates* $t_e$ if it has the same distribution as

$$
\sum_{e\in\mathcal{E}}\sum_{k=1}^{N_e}\varepsilon_{e,k}\,x_e .
$$
:::

Such variables $N_e$ and $\varepsilon_{e,k}$ exist by {prf:ref}`thm-independent-variables-and-products`(2). The sum is a random vector: on
each of the countably many events that prescribe the values of all $N_e$ it is a finite sum of random vectors. By
{prf:ref}`thm-independent-variables-and-products`(1) its distribution depends only on the vectors and the rates. A vector with the rate $0$
does not occur, almost surely, and the empty sum is $0$.

:::{prf:proposition} First properties of signed Poisson sums
:label: prop-signed-poisson-sums

Let $I$ be a finite set, and let $Y$ be a signed Poisson sum of a finite family $(x_e)_{e\in\mathcal{E}}$ of vectors in $\mathbb{R}^I$ with
the rates $t_e\geq0$. We write $x_{e,i}$ for the coordinate of $x_e$ with the index $i\in I$.

1. Let $N_e^+$ and $N_e^-$, for $e\in\mathcal{E}$, be independent random variables such that $N_e^+$ and $N_e^-$ have the Poisson
   distribution with the parameter $\frac{t_e}2$. Then $Y$ has the same distribution as $\sum_{e\in\mathcal{E}}(N_e^+-N_e^-)\,x_e$.
1. If $J$ is a finite set and $A\colon\mathbb{R}^I\to\mathbb{R}^J$ is a linear map, then $AY$ is a signed Poisson sum of the vectors $Ax_e$
   with the same rates $t_e$. The random vector $-Y$ has the same distribution as $Y$.
1. For every $\theta\in\mathbb{R}^I$ the random variable $e^{\langle\theta,Y\rangle}$ is integrable, and

   $$
     \mathbb{E}\big(e^{\langle\theta,Y\rangle}\big)=\exp\Big(\sum_{e\in\mathcal{E}}t_e\big(\cosh\langle\theta,x_e\rangle-1\big)\Big) .
   $$
1. $Y$ is square integrable, $\mathbb{E}(Y_i)=0$, and
   $\operatorname{Cov}(Y_i,Y_j)=\mathbb{E}(Y_iY_j)=\sum_{e\in\mathcal{E}}t_ex_{e,i}x_{e,j}$ for all $i,j\in I$. So the covariance matrix of
   $Y$ is $\sum_{e\in\mathcal{E}}t_ex_ex_e^{\mathsf T}$, and $\mathbb{E}(|Y|^2)=\sum_{e\in\mathcal{E}}t_e|x_e|^2$.
1. Let $M$ be the subgroup of $\mathbb{R}^I$ that is generated by the vectors $x_e$. It is countable, and $P(Y\in M)=1$. So $Y$ is discrete.
   Moreover $H(Y)<\infty$.
:::

:::{prf:proof}
(1) Let $N$ have the Poisson distribution with the parameter $t\geq0$, let $\varepsilon_1,\varepsilon_2,\dots$ take the values $1$ and $-1$
with the probability $\frac12$ each, and let all these variables be independent. Let $M^+$ be the number of the $k\leq N$ with
$\varepsilon_k=1$, and let $M^-=N-M^+$. For $a,b\in\mathbb{N}$ the event that $M^+=a$ and $M^-=b$ is the event that $N=a+b$ and that exactly
$a$ of the numbers $\varepsilon_1,\dots,\varepsilon_{a+b}$ are $1$. So by independence

$$
P(M^+=a,\,M^-=b)=e^{-t}\,\frac{t^{a+b}}{(a+b)!}\binom{a+b}a2^{-(a+b)}
=e^{-t/2}\,\frac{(t/2)^a}{a!}\cdot e^{-t/2}\,\frac{(t/2)^b}{b!} .
$$

A probability measure on the countable set $\mathbb{N}\times\mathbb{N}$ is determined by its values at the points
({prf:ref}`prop-measures-on-countable-spaces`(1)). So the distribution of $(M^+,M^-)$ is the product of two Poisson distributions with the
parameter $\frac t2$. We apply this to the variables of {prf:ref}`def-signed-poisson-sum`, for each $e\in\mathcal{E}$, and obtain $M_e^+$
and $M_e^-$ with $\sum_{k=1}^{N_e}\varepsilon_{e,k}=M_e^+-M_e^-$. By {prf:ref}`prop-independent-blocks` the pairs $(M_e^+,M_e^-)$ for
different $e$ are independent. So by {prf:ref}`thm-independent-variables-and-products`(1) the distribution of the family of all $M_e^+$ and
$M_e^-$ is the product of the Poisson distributions with the parameters $\frac{t_e}2$, which is also the distribution of the family of all
$N_e^+$ and $N_e^-$. Hence $\sum_e(N_e^+-N_e^-)x_e$ has the same distribution as $\sum_e(M_e^+-M_e^-)x_e$, and this is the distribution of
$Y$.

(2) The first claim follows if we apply $A$ to the sum in {prf:ref}`def-signed-poisson-sum`. For the second claim we exchange $N_e^+$ and
$N_e^-$ in (1): this does not change the distribution of the family of these variables, and it replaces the sum by its negative.

In the rest of the proof let $D_e=N_e^+-N_e^-$ with the variables of (1). All claims depend only on the distribution of $Y$
({prf:ref}`prop-expectation-from-distribution`). So we may assume that $Y=\sum_eD_ex_e$. The variables $D_e$ are independent by
{prf:ref}`prop-independent-blocks`.

(3) Let $a_e=\langle\theta,x_e\rangle$. Then $e^{\langle\theta,Y\rangle}$ is the product of the independent variables $e^{a_eN_e^+}$ and
$e^{-a_eN_e^-}$ for $e\in\mathcal{E}$. By {prf:ref}`thm-sums-of-poisson-variables`(1) they are integrable, with the expectations
$\exp(\frac{t_e}2(e^{a_e}-1))$ and $\exp(\frac{t_e}2(e^{-a_e}-1))$. The product of these two numbers is $\exp(t_e(\cosh a_e-1))$, and the
claim follows from {prf:ref}`thm-expectation-of-independent-product`(3).

(4) By {prf:ref}`thm-sums-of-poisson-variables`(2) the variables $N_e^+$ and $N_e^-$ have the mean $\frac{t_e}2$ and the variance
$\frac{t_e}2$. So $\mathbb{E}(D_e)=0$, and $\mathbb{E}(D_e^2)=\operatorname{Var}(D_e)=t_e$ by {prf:ref}`thm-variance-of-sums`(2) and
{prf:ref}`prop-rules-for-variance`(2). For $e\neq f$ we have $\mathbb{E}(D_eD_f)=\mathbb{E}(D_e)\,\mathbb{E}(D_f)=0$ by
{prf:ref}`thm-expectation-of-independent-product`(2). Since $Y_i=\sum_eD_ex_{e,i}$, it follows that $Y$ is square integrable, that
$\mathbb{E}(Y_i)=0$, and that $\mathbb{E}(Y_iY_j)=\sum_{e,f}x_{e,i}x_{f,j}\,\mathbb{E}(D_eD_f)=\sum_et_ex_{e,i}x_{e,j}$. The sum over $i=j$
gives $\mathbb{E}(|Y|^2)$.

(5) The group $M$ is the image of the countable group $\mathbb{Z}^{\mathcal{E}}$ under the map $k\mapsto\sum_ek_ex_e$, so it is countable,
and $Y=\sum_eD_ex_e$ has its values in $M$. The family $D=(D_e)_{e\in\mathcal{E}}$ is a discrete random variable with values in
$\mathbb{Z}^{\mathcal{E}}$, and $Y$ is the image of $D$ under the map $k\mapsto\sum_ek_ex_e$. So items (3) and (5) of
{prf:ref}`prop-shannon-entropy` give $H(Y)\leq H(D)\leq\sum_eH(D_e)$, and $H(D_e)<\infty$ by
{prf:ref}`prop-entropy-of-an-integer-variable`(1), since $D_e$ is a square integrable variable with integer values.
:::

(sec-poisson-insertion-and-gaussian-translation)=
## Insertion and translation

The proof of the lower bound for the entropy uses two formulas for a change of variables. The first one compares a Poisson variable $N$ with
$N+1$, and the second one compares a Gaussian vector with a translate of it.

:::{prf:lemma} Insertion identity for Poisson variables
:label: lem-poisson-insertion-identity

Let $\lambda\geq0$, let $N$ be a random variable with the Poisson distribution with the parameter $\lambda$, and let $R$ be a random
variable on the same probability space with values in a measurable space $S$ that is independent of $N$.

1. If $g\colon\mathbb{N}\times S\to[0,\infty]$ is measurable, then $\mathbb{E}(N\,g(N,R))=\lambda\,\mathbb{E}(g(N+1,R))$, where
   $0\cdot\infty=0$.
1. Let $\lambda>0$, and let $g\colon\mathbb{N}\times S\to\mathbb{R}$ be a measurable function such that $N\,g(N,R)$ is integrable. Then
   $g(N+1,R)$ is integrable, and $\mathbb{E}(N\,g(N,R))=\lambda\,\mathbb{E}(g(N+1,R))$.
:::

:::{prf:proof}
(1) For $k\in\mathbb{N}$ let $c_k=\mathbb{E}(g(k,R))\in[0,\infty]$. The variables $1_{\{N=k\}}$ and $g(k,R)$ are independent by
{prf:ref}`prop-independent-blocks`(2). We decompose the probability space into the events $\{N=k\}$, and
{prf:ref}`thm-expectation-of-independent-product`(1) and {prf:ref}`prop-integral-of-nonnegative-functions`(2) give

$$
\begin{aligned}
\mathbb{E}(N\,g(N,R))&=\sum_{k\geq0}k\,P(N=k)\,c_k=\sum_{k\geq1}e^{-\lambda}\frac{\lambda^k}{(k-1)!}\,c_k\\
&=\lambda\sum_{l\geq0}e^{-\lambda}\frac{\lambda^l}{l!}\,c_{l+1}=\lambda\sum_{l\geq0}P(N=l)\,c_{l+1},
\end{aligned}
$$

and in the same way $\mathbb{E}(g(N+1,R))=\sum_{l\geq0}P(N=l)\,c_{l+1}$.

(2) By (1), applied to $|g|$, we have $\lambda\,\mathbb{E}(|g(N+1,R)|)=\mathbb{E}(N\,|g(N,R)|)<\infty$. So $g(N+1,R)$ is integrable. We
apply (1) to the positive part and to the negative part of $g$ and subtract the two equations.
:::

:::{prf:lemma} Translation of a standard Gaussian vector
:label: lem-translation-of-a-gaussian-vector

Let $d\geq1$, let $G$ be a standard Gaussian vector in $\mathbb{R}^d$, that is, a random vector with the distribution $N(0,I_d)$, let $R$ be
a random variable on the same probability space with values in a measurable space $S$ that is independent of $G$, and let
$v\in\mathbb{R}^d$.

1. If $\psi\colon S\times\mathbb{R}^d\to[0,\infty]$ is measurable, then

   $$
     \mathbb{E}\big(\psi(R,G+v)\big)=\mathbb{E}\big(\psi(R,G)\,e^{\langle v,G\rangle-|v|^2/2}\big) .
   $$

   If $\psi\colon S\times\mathbb{R}^d\to\mathbb{R}$ is measurable and one of the two random variables in this equation is integrable, then
   the other one is integrable too, and the equation holds.
1. $\mathbb{E}(e^{\langle v,G\rangle})=e^{|v|^2/2}$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-multivariate-normal-distributions`(3) the vector $G$ has the density $\gamma(x)=(2\pi)^{-d/2}e^{-|x|^2/2}$ with respect
to Lebesgue measure. For all $x\in\mathbb{R}^d$ we have

$$
\gamma(x-v)=\gamma(x)\,e^{\langle v,x\rangle-|v|^2/2} .
$$

Let $\rho$ be the distribution of $R$. By {prf:ref}`thm-independent-variables-and-products`(1) the distribution of $(R,G)$ is the product of
$\rho$ and the distribution of $G$. Let $\psi\geq0$. By {prf:ref}`prop-expectation-from-distribution`(1), {prf:ref}`thm-tonelli`,
{prf:ref}`thm-integration-with-density`(1), and the invariance of Lebesgue measure under translations
({prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2)),

$$
\begin{aligned}
\mathbb{E}(\psi(R,G+v))&=\int_S\int_{\mathbb{R}^d}\psi(r,x+v)\,\gamma(x)\,dx\,d\rho(r)\\
&=\int_S\int_{\mathbb{R}^d}\psi(r,x)\,\gamma(x-v)\,dx\,d\rho(r)\\
&=\mathbb{E}\big(\psi(R,G)\,e^{\langle v,G\rangle-|v|^2/2}\big) .
\end{aligned}
$$

If $\psi$ has real values, then this equation for $|\psi|$ shows that both variables are integrable if one of them is, and the equation for
$\psi$ is the difference of the equations for its positive and its negative part.

(2) This is (1) for the constant function $\psi=1$, multiplied by $e^{|v|^2/2}$.
:::

(sec-discrete-vector-in-gaussian-noise)=
## A discrete vector in Gaussian noise

Let $V$ be a random vector with countably many values, and let $G$ be an independent standard Gaussian vector. An observer of $V+G$ who
knows the distribution of $V$ can estimate $V$. The following proposition says that the mean squared error of a suitable estimate is at most
$8H(V)$, in every dimension. The estimate is the value $u$ of $V$ that is most plausible after the observation, where the values with a
small probability are penalised.

:::{prf:proposition} Estimate of a discrete vector in Gaussian noise
:label: prop-discrete-vector-in-gaussian-noise

Let $d\geq1$, let $V$ be a discrete random variable with values in $\mathbb{R}^d$, and let $G$ be a random vector on the same probability
space that has the distribution $N(0,I_d)$ and is independent of $V$. Then there is a Borel map $h\colon\mathbb{R}^d\to\mathbb{R}^d$ with

$$
\mathbb{E}\big(|h(V+G)-V|^2\big)\leq8H(V) .
$$

The map can be chosen such that $P(V=h(z))>0$ for every $z\in\mathbb{R}^d$.
:::

:::{prf:proof}
Let $U$ be the set of the $u\in\mathbb{R}^d$ with $\pi(u)=P(V=u)>0$. Since $V$ is discrete, $U$ is countable and nonempty, and $P(V\in
U)=1$. If $H(V)=\infty$, then we can take a constant map $h$ with a value in $U$. Suppose that $H(V)<\infty$. For $u\in U$ let
$\ell(u)=\log\frac1{\pi(u)}\geq0$. Then $\ell(V)$ is defined almost surely, and $\mathbb{E}(\ell(V))=\sum_{u\in U}\pi(u)\ell(u)=H(V)$.

*The map $h$.* For $z\in\mathbb{R}^d$ and $u\in U$ let

$$
s(z,u)=\langle z,u\rangle-\frac{|u|^2}2-2\ell(u) .
$$

We claim that for every $z$ the function $s(z,\cdot)$ has a maximum on $U$. Fix a point $u_0\in U$. Since $\langle
z,u\rangle-\frac12|u|^2=\frac12|z|^2-\frac12|z-u|^2\leq\frac12|z|^2$, the inequality $s(z,u)\geq s(z,u_0)$ implies
$2\ell(u)\leq\frac12|z|^2-s(z,u_0)$. So it implies that $\pi(u)$ is at least a positive number that does not depend on $u$, and only
finitely many $u\in U$ have this property. Hence there is a maximum. We enumerate $U$ as a finite or infinite sequence $u_1,u_2,\dots$
without repetitions, and let $h(z)$ be the first $u_j$ at which $s(z,\cdot)$ has its maximum. The set of the $z$ with $h(z)=u_j$ is defined
by the countably many conditions $s(z,u_j)>s(z,u_i)$ for $i<j$ and $s(z,u_j)\geq s(z,u_i)$ for $i>j$. So it is a Borel set, and $h$ is a
Borel map with values in $U$.

*Comparison of the values of $s$.* Let $u,v\in U$ and $g\in\mathbb{R}^d$. Since $\langle
v,u-v\rangle-\frac12|u|^2+\frac12|v|^2=-\frac12|u-v|^2$, we have

$$
s(v+g,u)-s(v+g,v)=\langle g,u-v\rangle-\frac{|u-v|^2}2-2\ell(u)+2\ell(v) .
$$

For $u=h(v+g)$ the left side is $\geq0$. We put

$$
m(v,g)=\sup_{u\in U}\Big(\langle g,u-v\rangle-\frac{|u-v|^2}4-2\ell(u)\Big) .
$$

This number is finite, since $\langle g,w\rangle-\frac14|w|^2\leq|g|^2$ for all $w\in\mathbb{R}^d$. We obtain

$$
\frac14\,|h(v+g)-v|^2\leq m(v,g)+2\ell(v) .
$$

Let $M=m(V,G)$, which is defined almost surely. It is a random variable, as the supremum of countably many random variables. So almost
surely

$$
|h(V+G)-V|^2\leq4M+8\ell(V) .
$$ (eq-error-of-the-estimate-and-supremum)

*The expectation of $M$ is at most $0$.* An exponential of a supremum is at most the sum of the exponentials. Since $e^{-\ell(u)}=\pi(u)$,
and since $V$ and $G$ are independent,

$$
\begin{aligned}
\mathbb{E}(e^{M/2})&\leq\mathbb{E}\Big(\sum_{u\in U}\pi(u)\,e^{\frac12\langle G,u-V\rangle-\frac18|u-V|^2}\Big)\\
&=\sum_{u\in U}\sum_{v\in U}\pi(u)\,\pi(v)\,e^{-\frac18|u-v|^2}\,\mathbb{E}\big(e^{\frac12\langle G,u-v\rangle}\big) .
\end{aligned}
$$

By {prf:ref}`lem-translation-of-a-gaussian-vector`(2) the last expectation is $e^{\frac18|u-v|^2}$. So the double sum is
$\sum_{u,v}\pi(u)\pi(v)=1$, and $\mathbb{E}(e^{M/2})\leq1$. The term $u=V$ in the supremum shows that $M\geq-2\ell(V)$, and $e^a\geq1+a$ for
every real $a$ ({prf:ref}`prop-convex-elementary-functions`(1)) shows that $M\leq2(e^{M/2}-1)$. Both bounds are integrable, since
$\mathbb{E}(\ell(V))=H(V)<\infty$. So $M$ is integrable, and $\mathbb{E}(M)\leq2(\mathbb{E}(e^{M/2})-1)\leq0$. Now
{eq}`eq-error-of-the-estimate-and-supremum` gives $\mathbb{E}(|h(V+G)-V|^2)\leq4\,\mathbb{E}(M)+8\,\mathbb{E}(\ell(V))\leq8H(V)$.
:::

The proposition needs no moments of $V$. The constant $8$ is enough for the results below, in which it occurs only as a constant factor. If
$V$ is square integrable, then it can be replaced by $2$, for another map $h$; this is not proved here.

(sec-lower-bound-entropy-signed-poisson)=
## The lower bound for the entropy

:::{prf:theorem} Entropy of a signed Poisson sum
:label: thm-entropy-signed-poisson-sum

Let $I$ be a finite set, and let $Y$ be a signed Poisson sum of a finite family $(x_e)_{e\in\mathcal{E}}$ of vectors in $\mathbb{R}^I$ with
the rates $t_e\geq0$. Let $d\geq1$, let $A\colon\mathbb{R}^I\to\mathbb{R}^d$ be a linear map, and let $v_e=Ax_e$ for $e\in\mathcal{E}$. Let

$$
\begin{aligned}
C_A&=\sum_{e\in\mathcal{E}}t_ev_ev_e^{\mathsf T},\qquad
E_A=\operatorname{tr}C_A=\sum_{e\in\mathcal{E}}t_e|v_e|^2,\\
K_A&=\sum_{e,f\in\mathcal{E}}t_et_f\,\langle v_e,v_f\rangle\,\sinh\langle v_e,v_f\rangle .
\end{aligned}
$$

So $C_A$ is the covariance matrix of $AY$, and $E_A=\mathbb{E}(|AY|^2)$. We have $H(Y)<\infty$ and $K_A\geq0$.

1. $E_A\leq\sqrt{8H(Y)}\,\big(\sqrt{E_A}+\sqrt{K_A}\big)$.
1. Let $b\geq0$ and $L\geq0$ be real numbers such that $|v_e|^2\leq b$ for every $e\in\mathcal{E}$ with $t_e>0$, and such that every
   eigenvalue of $C_A$ is at most $L$. Then

   $$
     E_A\leq8\big(1+\sqrt{Le^b}\big)^2H(Y)\leq16\big(1+Le^b\big)H(Y) .
   $$
:::

:::{prf:proof}
By items (2), (4), and (5) of {prf:ref}`prop-signed-poisson-sums`, $AY$ is a signed Poisson sum of the vectors $v_e$ with the rates $t_e$,
the matrix $C_A$ is its covariance matrix, $E_A=\mathbb{E}(|AY|^2)$, and $H(Y)<\infty$. We have $K_A\geq0$, because $a\sinh a\geq0$ for
every real $a$.

(1) The claim depends only on the vectors, the rates, and the distribution of $Y$. So by {prf:ref}`prop-signed-poisson-sums`(1) and
{prf:ref}`thm-independent-variables-and-products`(2) we may assume that $Y=\sum_e(N_e^+-N_e^-)x_e$, where $N_e^+$ and $N_e^-$ have the
Poisson distribution with the parameter $\frac{t_e}2$, and that there is a standard Gaussian vector $G$ in $\mathbb{R}^d$ such that $G$ and
all $N_e^+$ and $N_e^-$ are independent. Let

$$
V=AY=\sum_{e\in\mathcal{E}}(N_e^+-N_e^-)\,v_e .
$$

Then $V$ is discrete, $H(V)\leq H(Y)$ by {prf:ref}`prop-shannon-entropy`(3), and $V$ and $G$ are independent by
{prf:ref}`prop-independent-blocks`. Let $h$ be the map of {prf:ref}`prop-discrete-vector-in-gaussian-noise`, and let $W=h(V+G)$. So

$$
\mathbb{E}(|W-V|^2)\leq8H(V)\leq8H(Y)<\infty .
$$ (eq-risk-bound-for-poisson-image)

Since $\mathbb{E}(|V|^2)=E_A<\infty$ and $|W|^2\leq2|W-V|^2+2|V|^2$, the vector $W$ is square integrable. The variables $N_e^+$ and $N_e^-$
are square integrable by {prf:ref}`thm-sums-of-poisson-variables`(2). Products of two square integrable real variables are integrable by
{prf:ref}`thm-hoelder-inequality-integrals`(1).

*A formula for $\mathbb{E}\langle W,V\rangle$.* Let $e\in\mathcal{E}$ with $t_e>0$, and write $v=v_e$. We apply
{prf:ref}`lem-poisson-insertion-identity`(2) to $N_e^+$, with $\lambda=\frac{t_e}2$, with the variable $R=(V-N_e^+v,\,G)$, which is a
function of $G$ and of the other Poisson variables and so is independent of $N_e^+$, and with the function $g(k,(y,z))=\langle
h(y+kv+z),v\rangle$. Then $g(N_e^+,R)=\langle W,v\rangle$ and $g(N_e^++1,R)=\langle h(V+G+v),v\rangle$. Since $N_e^+\langle W,v\rangle$ is
integrable, the lemma says that $\langle h(V+G+v),v\rangle$ is integrable, and

$$
\mathbb{E}\big(N_e^+\langle W,v\rangle\big)=\frac{t_e}2\,\mathbb{E}\big(\langle h(V+G+v),v\rangle\big)
=\frac{t_e}2\,\mathbb{E}\big(\langle W,v\rangle\,e^{\langle v,G\rangle-|v|^2/2}\big) .
$$

The second equality is {prf:ref}`lem-translation-of-a-gaussian-vector`(1) with $R=V$ and $\psi(y,z)=\langle h(y+z),v\rangle$, and the last
variable is integrable. In the same way we treat $N_e^-$, with $R=(V+N_e^-v,\,G)$ and the function $g(k,(y,z))=\langle h(y-kv+z),v\rangle$,
and we apply {prf:ref}`lem-translation-of-a-gaussian-vector` to $-v$. This gives

$$
\mathbb{E}\big(N_e^-\langle W,v\rangle\big)=\frac{t_e}2\,\mathbb{E}\big(\langle W,v\rangle\,e^{-\langle v,G\rangle-|v|^2/2}\big) .
$$

We subtract the two equations and obtain

$$
\mathbb{E}\big((N_e^+-N_e^-)\langle W,v_e\rangle\big)
=t_e\,e^{-|v_e|^2/2}\,\mathbb{E}\big(\langle W,v_e\rangle\sinh\langle v_e,G\rangle\big) .
$$

If $t_e=0$, then $N_e^+=N_e^-=0$ almost surely, and we omit $e$ in the sums. For $z\in\mathbb{R}^d$ let

$$
S(z)=\sum_{e\in\mathcal{E}}t_e\,e^{-|v_e|^2/2}\,\sinh(\langle v_e,z\rangle)\,v_e .
$$

Then the sum over all $e$ of the previous equations is

$$
\mathbb{E}\langle W,V\rangle=\mathbb{E}\langle W,S(G)\rangle .
$$ (eq-pairing-with-hyperbolic-sine)

*The moments of $S(G)$.* Let $v,w\in\mathbb{R}^d$. By {prf:ref}`lem-translation-of-a-gaussian-vector`(2) we have $\mathbb{E}(e^{\langle
v,G\rangle})=\mathbb{E}(e^{-\langle v,G\rangle})=e^{|v|^2/2}$, so $\mathbb{E}(\sinh\langle v,G\rangle)=0$ and $\mathbb{E}(\cosh\langle
v,G\rangle)=e^{|v|^2/2}$. Since $\sinh a\,\sinh a'=\frac12(\cosh(a+a')-\cosh(a-a'))$ for all real $a$ and $a'$,

$$
\begin{aligned}
\mathbb{E}\big(\sinh\langle v,G\rangle\,\sinh\langle w,G\rangle\big)&=\frac12\Big(e^{|v+w|^2/2}-e^{|v-w|^2/2}\Big)\\
&=e^{(|v|^2+|w|^2)/2}\,\sinh\langle v,w\rangle .
\end{aligned}
$$

So $S(G)$ is square integrable, $\mathbb{E}(S(G))=0$, and

$$
\begin{aligned}
\mathbb{E}(|S(G)|^2)&=\sum_{e,f\in\mathcal{E}}t_et_f\,e^{-(|v_e|^2+|v_f|^2)/2}\,\langle v_e,v_f\rangle\,
\mathbb{E}\big(\sinh\langle v_e,G\rangle\,\sinh\langle v_f,G\rangle\big)\\
&=\sum_{e,f\in\mathcal{E}}t_et_f\,\langle v_e,v_f\rangle\,\sinh\langle v_e,v_f\rangle=K_A .
\end{aligned}
$$

Since $V$ and $S(G)$ are independent and integrable, $\mathbb{E}\langle V,S(G)\rangle=\langle\mathbb{E}(V),\mathbb{E}(S(G))\rangle=0$, by
{prf:ref}`thm-expectation-of-independent-product`(2) for each coordinate. So {eq}`eq-pairing-with-hyperbolic-sine` can be written as

$$
\mathbb{E}\langle W,V\rangle=\mathbb{E}\langle W-V,S(G)\rangle .
$$

*Conclusion.* By the Cauchy–Schwarz inequality, which is {prf:ref}`thm-hoelder-inequality-integrals`(1) with the exponents $2$ and $2$, we
have $|\mathbb{E}\langle X,X'\rangle|\leq\mathbb{E}(|X|\,|X'|)\leq\mathbb{E}(|X|^2)^{1/2}\,\mathbb{E}(|X'|^2)^{1/2}$ for square integrable
random vectors $X$ and $X'$. So {eq}`eq-risk-bound-for-poisson-image` gives

$$
\begin{aligned}
E_A&=\mathbb{E}\langle V-W,V\rangle+\mathbb{E}\langle W,V\rangle
=\mathbb{E}\langle V-W,V\rangle+\mathbb{E}\langle W-V,S(G)\rangle\\
&\leq\sqrt{8H(Y)}\,\big(\sqrt{E_A}+\sqrt{K_A}\big) .
\end{aligned}
$$

(2) For real $a\geq0$ we have $\sinh a=\frac12e^a(1-e^{-2a})\leq ae^a$, because $e^{-2a}\geq1-2a$
({prf:ref}`prop-convex-elementary-functions`(1)). So $a\sinh a\leq a^2e^{|a|}$ for every real $a$. If $t_e>0$ and $t_f>0$, then $|\langle
v_e,v_f\rangle|\leq|v_e|\,|v_f|\leq b$. Hence

$$
K_A\leq e^b\sum_{e,f\in\mathcal{E}}t_et_f\,\langle v_e,v_f\rangle^2
=e^b\sum_{e\in\mathcal{E}}t_e\,\langle v_e,C_Av_e\rangle .
$$

The matrix $C_A$ is symmetric and all its eigenvalues are at most $L$. So $\langle x,C_Ax\rangle\leq L|x|^2$ for every $x\in\mathbb{R}^d$,
by {prf:ref}`thm-finite-dimensional-spectral-theorem`(2), and $K_A\leq Le^b\sum_et_e|v_e|^2=Le^bE_A$. Now (1) gives
$E_A\leq\sqrt{8H(Y)}\,\sqrt{E_A}\,(1+\sqrt{Le^b})$. If $E_A>0$, then we divide by $\sqrt{E_A}$ and square, and get the first inequality in
(2), which is trivial if $E_A=0$. The second one follows from $(1+c)^2\leq2(1+c^2)$ for real $c$.
:::

If $A$ is the identity, then the theorem compares the expected squared length of $Y$ with the entropy of $Y$, and the bound depends on the
largest eigenvalue of the covariance matrix of $Y$. The map $A$ allows us to remove this dependence: it can shorten the vectors in the
directions in which $Y$ has a large variance. A suitable choice gives the following result, in which there is no condition on the
eigenvalues.

:::{prf:corollary} Entropy and truncated eigenvalues of the covariance matrix
:label: cor-truncated-covariance-entropy

Let $I$ be a finite nonempty set, and let $Y$ be a signed Poisson sum of a finite family $(x_e)_{e\in\mathcal{E}}$ of vectors in
$\mathbb{R}^I$ with the rates $t_e\geq0$. Let $C=\sum_{e\in\mathcal{E}}t_ex_ex_e^{\mathsf T}$ be the covariance matrix of $Y$, and let
$\lambda_1,\dots,\lambda_n$, with $n=|I|$, be the eigenvalues of $C$, each of them repeated according to the dimension of its eigenspace.
Let $T>0$ and $b\geq0$ be real numbers such that $|x_e|^2\leq b$ for every $e\in\mathcal{E}$ with $t_e>0$. Then

$$
\sum_{j=1}^n\min\Big(\frac{\lambda_j}T,\,1\Big)\leq16\big(1+e^{b/T}\big)H(Y) .
$$
:::

:::{prf:proof}
We number the elements of $I$ and identify $\mathbb{R}^I$ with $\mathbb{R}^n$. The matrix $C$ is symmetric, and $\langle
x,Cx\rangle=\sum_et_e\langle x,x_e\rangle^2\geq0$ for all $x\in\mathbb{R}^n$. So by {prf:ref}`thm-finite-dimensional-spectral-theorem`(2)
there is an orthonormal basis $w_1,\dots,w_n$ of $\mathbb{R}^n$ with $Cw_j=\lambda_jw_j$ for all $j$, and all $\lambda_j$ are $\geq0$. Let
$A$ be the linear map with $Aw_j=\max(T,\lambda_j)^{-1/2}\,w_j$ for $j=1,\dots,n$. It is symmetric, and $|Ax|^2\leq\frac1T|x|^2$ for all
$x$. So $|Ax_e|^2\leq\frac bT$ if $t_e>0$. The matrix of {prf:ref}`thm-entropy-signed-poisson-sum` is

$$
C_A=\sum_{e\in\mathcal{E}}t_e\,(Ax_e)(Ax_e)^{\mathsf T}=ACA^{\mathsf T}=ACA ,
$$

and $C_Aw_j=\frac{\lambda_j}{\max(T,\lambda_j)}\,w_j=\min(\frac{\lambda_j}T,1)\,w_j$ for all $j$. So all eigenvalues of $C_A$ are at most
$1$, and $E_A=\operatorname{tr}C_A=\sum_j\min(\frac{\lambda_j}T,1)$, because the trace of a matrix does not change if the matrix is written
in another basis ({prf:ref}`prop-trace-of-a-product`). The claim is {prf:ref}`thm-entropy-signed-poisson-sum`(2) with $L=1$ and with $\frac
bT$ in place of $b$.
:::

:::{prf:example} The hypotheses of the theorem
:label: ex-entropy-of-signed-poisson-sums

1. *The order of magnitude.* Let $Y$ be a signed Poisson sum of the standard basis vectors of $\mathbb{R}^n$, where $n\geq1$, all with the
   rate $1$. By {prf:ref}`prop-signed-poisson-sums`(1) it has the same distribution as the family of $n$ independent variables $N_i^+-N_i^-$
   with integer values, where all $N_i^+$ and $N_i^-$ have the Poisson distribution with the parameter $\frac12$. Each coordinate has the
   mean $0$ and the variance $1$. So $\mathbb{E}(|Y|^2)=n$, and $H(Y)=nH(Y_1)$ by {prf:ref}`prop-shannon-entropy`(5).
   {prf:ref}`prop-entropy-of-an-integer-variable`(1) gives $H(Y_1)<\frac12\log(2\pi e\cdot\frac{13}{12})<\frac32$, since $2\pi
   e\cdot\frac{13}{12}<19<e^3$. The covariance matrix is the unit matrix. So {prf:ref}`thm-entropy-signed-poisson-sum`(2), for the identity
   map $A$ and $b=L=1$, says that $n\leq16(1+e)H(Y)$. Since $16(1+e)<60$, we get $\frac n{60}<H(Y)<\frac{3n}2$: the theorem gives the right
   order of magnitude.
1. *A bound for the eigenvalues is needed.* Let $Y$ be a signed Poisson sum of the vector $1$ in $\mathbb{R}^1=\mathbb{R}$ with the rate
   $t>0$. Then $\mathbb{E}(|Y|^2)=t$, while $0<H(Y)<\frac12\log(2\pi e(t+\frac1{12}))$; the entropy is positive because $Y$ is not constant.
   So $\mathbb{E}(|Y|^2)/H(Y)$ tends to $\infty$ for $t\to\infty$, although the vector has the length $1$. The only eigenvalue of the
   covariance matrix is $t$.
1. *A bound for the lengths is needed.* Let $s\geq1$, and let $Y$ be a signed Poisson sum of the vector $s$ in $\mathbb{R}$ with the rate
   $s^{-2}$. Then $\mathbb{E}(|Y|^2)=1$, and the only eigenvalue of the covariance matrix is $1$. The variable $Y/s$ has integer values and
   the second moment $s^{-2}\leq1$. So {prf:ref}`prop-entropy-of-an-integer-variable`(2) gives $H(Y)=H(Y/s)\leq\frac52\,s^{-2}(1+2\log s)$.
   For $b=s^2$, the square of the length of the vector, this says that

   $$
     \mathbb{E}(|Y|^2)\geq\frac25\cdot\frac b{1+\log b}\,H(Y) .
   $$

   So the factor $e^b$ in the theorem cannot be replaced by a constant. The example does not show that this factor has to grow exponentially
   with $b$.
:::

(sec-random-integer-relations)=
## Random integer relations

Let $(s_i)_{i\in I}$ be a finite family of elements of an abelian group $\Gamma$. An *integer relation* among these elements is a family
$y\in\mathbb{Z}^I$ with $\sum_{i\in I}y_is_i=0$. For an integer $r\geq1$ the family is called $r$-independent if the only integer relation
$y$ with $|y_i|\leq r$ for all $i\in I$ is $y=0$ ({prf:ref}`def-proportional-independence`(2)). If many of the elements are independent in
this sense, then a random relation is determined by a part of the information about its coordinates, and this gives a bound for its entropy.

:::{prf:lemma} Entropy of a random integer relation
:label: lem-entropy-of-random-relations

Let $\Gamma$ be an abelian group, let $(s_i)_{i\in I}$ be a finite family in $\Gamma$, let $r\geq1$ be an integer, and let $J\subseteq I$ be
a set such that the family $(s_i)_{i\in J}$ is $2r$-independent. For $i\in J$ let $g_i$ be a map from $\mathbb{Z}$ to a countable set, with
the $\sigma$-algebra of all its subsets, such that $|k-l|\leq2r$ for all $k,l\in\mathbb{Z}$ with $g_i(k)=g_i(l)$. Let $Y$ be a random
variable with values in $\mathbb{Z}^I$ such that $\sum_{i\in I}Y_is_i=0$ almost surely. Then

$$
H(Y)\leq\sum_{i\in I\setminus J}H(Y_i)+\sum_{i\in J}H(g_i(Y_i)) .
$$
:::

:::{prf:proof}
Let $C$ be the set of the $y\in\mathbb{Z}^I$ with $\sum_iy_is_i=0$. It is countable, and $P(Y\in C)=1$. Let $F(y)$ be the family with the
members $y_i$ for $i\in I\setminus J$ and $g_i(y_i)$ for $i\in J$. We show that $F$ is injective on $C$. Let $y,y'\in C$ with $F(y)=F(y')$.
Then the family $y-y'$ is an integer relation with $y_i-y'_i=0$ for $i\in I\setminus J$ and $|y_i-y'_i|\leq2r$ for $i\in J$. So $\sum_{i\in
J}(y_i-y'_i)s_i=0$, and $y=y'$ because $(s_i)_{i\in J}$ is $2r$-independent. By {prf:ref}`prop-shannon-entropy`(3) we have $H(Y)=H(F(Y))$,
and the claim follows from the subadditivity in {prf:ref}`prop-shannon-entropy`(5).
:::

There are two natural choices of the maps $g_i$. One can put $g_i(k)=k$ for $|k|>r$ and $g_i(k)=*$ for $|k|\leq r$, where $*$ is a further
point. Then only the exceptional values of $Y_i$ are revealed. Or one can write $k=(2r+1)j+l$ with integers $j$ and $l$ and $|l|\leq r$, and
put $g_i(k)=j$. Then $|g_i(k)|\leq\frac{|k|}r$ for all $k$, because $|k|\geq(2r+1)|j|-r\geq r|j|$ if $j\neq0$, and so the second moment of
$g_i(Y_i)$ is at most $r^{-2}$ times the second moment of $Y_i$. The next result uses the first choice.

:::{prf:corollary} Eigenvalues of matrices formed from integer relations
:label: cor-spectrum-relation-covariance

Let $\Gamma$ be an abelian group, and let $(s_i)_{i\in I}$ be a finite family in $\Gamma$, where $I$ has $m\geq1$ elements. Let $r\geq300$
be an integer, let

$$
T=\frac{r^2}{100\log r} ,
$$

let $0\leq\varepsilon\leq1$, and suppose that there is a set $J\subseteq I$ with $|J|\geq(1-\varepsilon)m$ such that the family $(s_i)_{i\in
J}$ is $2r$-independent. Let $(x_e)_{e\in\mathcal{E}}$ be a finite family of vectors $x_e=(x_{e,i})_{i\in I}$ in $\mathbb{Z}^I$ with

$$
\sum_{i\in I}x_{e,i}s_i=0\qquad\text{and}\qquad|x_{e,i}|\leq\frac r{50\log r}\quad(i\in I)
$$

for all $e\in\mathcal{E}$, and let $t_e\geq0$ be real numbers with $\sum_{e\in\mathcal{E}}t_ex_{e,i}^2\leq1$ for every $i\in I$. Let
$b\geq0$ be a real number with $|x_e|^2\leq b$ for every $e\in\mathcal{E}$ with $t_e>0$. Let $C=\sum_{e\in\mathcal{E}}t_ex_ex_e^{\mathsf
T}$, and let $\lambda_1,\dots,\lambda_m$ be the eigenvalues of $C$, each of them repeated according to the dimension of its eigenspace. Then

$$
\sum_{j=1}^m\min(\lambda_j,1)\leq16\big(1+e^{b/T}\big)\,m\,\big(\varepsilon\log r+r^{-20}\big) .
$$
:::

:::{prf:proof}
Let $Y$ be a signed Poisson sum of the vectors $x_e$ with the rates $Tt_e$. The vectors $x_e$ belong to the group $M$ of the integer
relations among the $s_i$, and so $M$ contains the group that they generate. By {prf:ref}`prop-signed-poisson-sums`(5) we may assume, after
a change of $Y$ on an event of probability $0$, that $Y$ has values in $M\subseteq\mathbb{Z}^I$.

*The coordinates of $Y$.* Let $i\in I$. By {prf:ref}`prop-signed-poisson-sums`(4) we have $\mathbb{E}(Y_i)=0$ and

$$
\operatorname{Var}(Y_i)=\mathbb{E}(Y_i^2)=T\sum_{e\in\mathcal{E}}t_ex_{e,i}^2\leq T .
$$

Let $u=\frac r{2T}=\frac{50\log r}r$. Then $|ux_{e,i}|\leq1$ for all $e$. For real $z$ with $|z|\leq1$ we have

$$
\cosh z-1=\sum_{k\geq1}\frac{z^{2k}}{(2k)!}\leq z^2\sum_{k\geq1}2^{-k}=z^2 .
$$

So {prf:ref}`prop-signed-poisson-sums`(3), with the vector $\theta$ that has the coordinate $\pm u$ at $i$ and the other coordinates $0$,
gives

$$
\mathbb{E}(e^{\pm uY_i})=\exp\Big(T\sum_{e\in\mathcal{E}}t_e\big(\cosh(ux_{e,i})-1\big)\Big)\leq e^{Tu^2} .
$$

By Chernoff's bound ({prf:ref}`prop-chernoff-bound`), applied to $Y_i$ and to $-Y_i$, and since $ur=\frac{r^2}{2T}$ and
$Tu^2=\frac{r^2}{4T}$,

$$
P(|Y_i|>r)\leq2e^{-ur+Tu^2}=2e^{-r^2/(4T)}=2e^{-25\log r}=q,\qquad\text{where }q=2r^{-25} .
$$

*Two entropy bounds.* We have $\log r\geq\log300>5$, because $e^5<3^5=243$. So $T\leq\frac{r^2}{500}$. Moreover $2\pi e<18$. For every $i\in
I$ {prf:ref}`prop-entropy-of-an-integer-variable`(1) gives

$$
H(Y_i)\leq\frac12\log\Big(2\pi e\Big(T+\frac1{12}\Big)\Big)\leq\frac12\log\Big(\frac{18r^2}{500}+\frac32\Big)\leq\log r .
$$

For $k\in\mathbb{Z}$ let $g(k)=k$ if $|k|>r$, and $g(k)=*$ if $|k|\leq r$, where $*\notin\mathbb{Z}$. By
{prf:ref}`prop-entropy-of-exceptional-values`, with the bound $T$ for the second moment and with the set of the integers $k$ with $|k|>r$,

$$
H(g(Y_i))\leq q\Big(1+\log\frac1q\Big)+\frac q2\log\Big(2\pi e\Big(\frac Tq+\frac1{12}\Big)\Big) .
$$

Here $\frac1q=\frac12r^{25}\leq r^{25}$, and $2\pi e(\frac Tq+\frac1{12})\leq18\cdot\frac{r^{27}}{1000}+\frac32\leq r^{27}$. So

$$
H(g(Y_i))\leq2r^{-25}\Big(1+25\log r+\frac{27}2\log r\Big)\leq78\,r^{-25}\log r\leq r^{-20} ,
$$

where we used that $1\leq\frac12\log r$ and that $78\log r\leq78r\leq r^5$.

*Conclusion.* If $g(k)=g(l)$, then $k=l$, or $|k|\leq r$ and $|l|\leq r$. In both cases $|k-l|\leq2r$. So
{prf:ref}`lem-entropy-of-random-relations` with $g_i=g$ for all $i\in J$ gives

$$
\begin{aligned}
H(Y)&\leq\sum_{i\in I\setminus J}H(Y_i)+\sum_{i\in J}H(g(Y_i))\\
&\leq(m-|J|)\log r+|J|\,r^{-20}\leq m\,\big(\varepsilon\log r+r^{-20}\big) .
\end{aligned}
$$

The covariance matrix of $Y$ is $TC$, with the eigenvalues $T\lambda_j$. We apply {prf:ref}`cor-truncated-covariance-entropy` to $Y$ with
the numbers $T$ and $b$. Its left side is $\sum_j\min(\lambda_j,1)$, and the claim follows.
:::

The bound for the coefficients holds for all relations with the coefficients $-1$, $0$, and $1$, because $\frac r{50\log r}\geq1$ for
$r\geq300$: the function $r\mapsto\frac r{\log r}$ is increasing for $r\geq e$, and $\log300<6$. For such relations the condition on the
numbers $t_e$ says that at every index $i$ the sum of the $t_e$ over the relations with $x_{e,i}\neq0$ is at most $1$. A set $J$ as in the
corollary exists if the family $(s_i)_{i\in I}$ has the property $\mathrm{PP}_{2r}(1-\varepsilon)$ of
{prf:ref}`def-proportional-independence`(2), as one sees from the weights $w(i)=1$. If $b\leq c\,\frac{r^2}{\log r}$ for a real number $c$,
then $e^{b/T}\leq e^{100c}$.

Let $\beta$ be the right side of the bound in the corollary. Every eigenvalue $\lambda_j\geq1$ contributes $1$ to the sum on the left side.
So at most $\beta$ of the eigenvalues are $\geq1$, and the sum of the other eigenvalues is at most $\beta$. On the other hand, the sum of
all eigenvalues is $\operatorname{tr}C=\sum_{i\in I}\sum_{e\in\mathcal{E}}t_ex_{e,i}^2$, and it is equal to $m$ if the condition on the
numbers $t_e$ holds with equality at every index $i$. In this case the relations lie in the mean close to a space of dimension at most
$\beta$, which is useful if $\beta$ is much smaller than $m$. Indeed, let $F$ be the space that is spanned by eigenvectors of $C$ for the
eigenvalues $\lambda_j\geq1$, and let $Q$ be the orthogonal projection onto the orthogonal complement of $F$. Then
$\sum_et_e|x_e|^2=\operatorname{tr}C=m$, while $\sum_et_e|Qx_e|^2=\operatorname{tr}(QCQ)$ is the sum of the eigenvalues $\lambda_j<1$, and
so at most $\beta$.

% history

The identity of {prf:ref}`lem-poisson-insertion-identity` without the second variable characterises the Poisson distributions. The textbook
of Last and Penrose proves this in its first proposition (Proposition 1.1, p. 2 of {cite}`LastPenrose2018`), describes the result as
essentially the case of a space with one point in the equation for the expectation of sums over the points of a Poisson process, and credits
this equation to Mecke (Theorem 4.1, pp. 26–27, and the historical notes, p. 273 of {cite}`LastPenrose2018`). The splitting of a Poisson
variable into two independent ones by independent random decisions, which gives {prf:ref}`prop-signed-poisson-sums`(1), is in the same book
(Proposition 1.3, p. 3 of {cite}`LastPenrose2018`). {prf:ref}`lem-translation-of-a-gaussian-vector` is the case of a finite-dimensional
space of the Cameron–Martin formula for the translates of a Gaussian measure (Theorem 4.44, p. 31 of {cite}`Hairer2009`).

{prf:ref}`prop-discrete-vector-in-gaussian-noise` belongs to a method in statistics that chooses a density from a countable set by the
likelihood of the data and by a penalty, which is given by the length of a code for the set. Barron, Huang, Li, and Luo prove that the
expected loss of this estimate is at most the least value of the sum of the relative entropy and the penalty; they take this theorem from
the thesis of Li of 1999 and describe it as a simplification of a conclusion of Barron and Cover from 1991 (Theorem 2.1 with its proof, pp.
14–15 of {cite}`BarronHuangLiLuo2008`). There the penalty is twice the length of the code. For a normal distribution with the variance $1$
the loss is a quarter of the squared distance of the means (p. 14 of {cite}`BarronHuangLiLuo2008`). If one takes the penalty
$2\log(1/\pi(u))$ for the mean $u$ and forms the average over all values of $V$, one obtains the constant $8=4\cdot2$ of the proposition.

A better constant follows from a formula of Guo, Shamai, and Verdú. In an article of 2005 they prove that the derivative of the mutual
information between the input and the output of a Gaussian channel with respect to the signal-to-noise ratio is half of the least mean
squared error (Theorems 1 and 2, p. 3 of the arXiv version of {cite}`GuoShamaiVerdu2005`). The least mean squared error does not increase
with this ratio, and the mutual information of $V$ and $V+G$ is at most $H(V)$. So for a square integrable $V$ the conditional expectation
of $V$ given $V+G$ has a mean squared error of at most $2H(V)$. With this estimate in place of the map $h$ the constants $8$ and $16$ in
{prf:ref}`thm-entropy-signed-poisson-sum`(2) would become $2$ and $4$.

{prf:ref}`thm-entropy-signed-poisson-sum` and {prf:ref}`cor-spectrum-relation-covariance` come from a preprint by Lupini on Sidon sets,
which has not been refereed (Theorem 7.3 and Corollary 7.4 of {cite}`LupiniSidon2026`). The preprint obtains from them conditions that a
counterexample to a statement on partitions of Sidon sets would have to satisfy. It uses the theorem again for finite families of nonzero
integers that have the property $\mathrm{PP}_{2r}(\alpha)$ of {prf:ref}`def-proportional-independence`(2) for a large integer $r$ and a
number $\alpha$ close to $1$: these can be coloured with two colours such that no nonzero integer relation whose norm is small in comparison
with $r$ is supported on one colour (Sections 7.2 and 7.3 of {cite}`LupiniSidon2026`). In the preprint the corollary is stated for relations
with the coefficients $-1$, $0$, and $1$, for all sufficiently large $r$, with $r^{-8}$ in place of $r^{-20}$, and with a constant that is
not specified. {prf:ref}`cor-truncated-covariance-entropy` and {prf:ref}`lem-entropy-of-random-relations` are steps of the proofs in the
preprint.

% formalisation-note

The formalisation links on this page point to Tau Ceti. The files in the folder `TauCeti/Probability/Distributions/CompoundPoisson` treat
the distribution of a sum of independent and identically distributed variables with a Poisson number of terms, which is called a compound
Poisson law there, with its images under homomorphisms, its moment generating function, and its covariance matrix. The file
`TauCeti/Probability/Distributions/Multinomial/Poisson.lean` contains the splitting of a Poisson variable, the file
`TauCeti/Probability/Distributions/Poisson/SizeBias.lean` contains the insertion identity for a Poisson distribution, without a second
variable, and the file `TauCeti/Probability/Distributions/Gaussian/Density.lean` contains the translation formula for the standard Gaussian
measure on a finite-dimensional space. The estimate of a discrete vector in Gaussian noise, the lower bound for the entropy, and its
corollaries were not found in Mathlib or in Tau Ceti.
