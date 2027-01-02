(sec-empirical-risk-minimisation)=
# Empirical risk minimisation

A predictor is a function that predicts an unknown output from an observed input, and its risk is the mean loss caused by wrong predictions. If the distribution of the inputs and the outputs is unknown, then one can choose from a given class a predictor
with the smallest mean loss on a sample of observations. This method is called empirical risk minimisation.

For example, let the input take the values $a$ and $b$ with the probability $\frac12$ each, and let the output be $1$ with the probability $0.8$ for the input $a$, and with the probability $0.3$ for the input $b$, and $0$ otherwise. The predictor with the smallest
probability of an error predicts $1$ for $a$ and $0$ for $b$. This probability is $\frac12\cdot0.2+\frac12\cdot0.3=0.25$. Suppose that the distribution is unknown, and that six observations are $(a,1)$, $(a,1)$, $(a,0)$, $(b,0)$, $(b,1)$, $(b,0)$. There are four functions from
$\{a,b\}$ to $\{0,1\}$. On the sample the function with $a\mapsto1$ and $b\mapsto0$ makes two errors, the two constant functions make three errors each, and the remaining function makes four errors. So empirical risk minimisation chooses the best predictor here. Its relative
frequency of errors on the sample is $\frac13$, and its true probability of an error is $\frac14$.

This page contains, as its main results, the predictors with the smallest risk for the squared loss ({prf:ref}`thm-regression-function`) and for classification ({prf:ref}`thm-bayes-classifier`); the bound for the risk of an empirical risk minimiser in a finite class
({prf:ref}`thm-finite-classes-of-predictors`); the no free lunch theorem ({prf:ref}`thm-no-free-lunch`), which shows that without a restriction of the class no method of learning succeeds for all distributions; the calibration of convex surrogate losses
({prf:ref}`thm-calibration-of-convex-surrogates`); and the Cover–Hart theorem on the rule of the nearest neighbour ({prf:ref}`thm-cover-hart`).

It also contains the definitions of loss functions, predictors, and the risk ({prf:ref}`def-risk-of-a-predictor`), of the empirical risk and its minimisers ({prf:ref}`def-empirical-risk`), and of the regularised empirical risk
({prf:ref}`def-regularised-empirical-risk`); the definitions of the conditional probabilities of the classes ({prf:ref}`def-conditional-class-probabilities`), of the surrogate risk ({prf:ref}`def-surrogate-risk`), and of the rule of the nearest neighbour
({prf:ref}`def-nearest-neighbour-rule`); the decomposition of the excess risk ({prf:ref}`prop-approximation-and-estimation-error`); the decomposition into bias, variance, and noise ({prf:ref}`thm-bias-variance-decomposition`); examples of overfitting
({prf:ref}`ex-overfitting`); and the selection of a predictor by a validation sample ({prf:ref}`prop-selection-by-validation`).

**Conventions.**
Let $\mathcal{X}$ and $\mathcal{Y}$ be measurable spaces, and let $(X,Y)$ be a random variable with values in $\mathcal{X}\times\mathcal{Y}$. We call $X$ the input and $Y$ the output. The distribution of $X$ is denoted by $P_X$. A sample is a sequence
$(X_1,Y_1),\dots,(X_n,Y_n)$ of independent random variables with the distribution of $(X,Y)$ that are independent of $(X,Y)$. A finite set carries the $\sigma$-algebra of all its subsets.

(sec-erm-risk)=
## Risk

:::{prf:definition} Loss function, predictor, and risk
:label: def-risk-of-a-predictor

Let $\mathcal{Z}$ be a measurable space, the space of the *predictions*, and let $\ell\colon\mathcal{Y}\times\mathcal{Z}\to[0,\infty)$ be a measurable function, the *loss function*. A *predictor* is a measurable map $f\colon\mathcal{X}\to\mathcal{Z}$. Its
*risk* is
$$
R(f)=\mathbb{E}\big(\ell(Y,f(X))\big)\in[0,\infty] .
$$
The *Bayes risk* $R^{*}$ is the infimum of $R(f)$ over all predictors $f$, and a *Bayes predictor* is a predictor $f$ with $R(f)=R^{*}$. If $R^{*}<\infty$, then $R(f)-R^{*}$ is the *excess risk* of $f$.

1. The *squared loss* is $\ell(y,z)=(y-z)^2$ for $\mathcal{Y}=\mathcal{Z}=\mathbb{R}$.
1. In *classification* $\mathcal{Y}=\mathcal{Z}$ is a finite set, the set of the *classes*, the loss is $\ell(y,z)=0$ for $y=z$ and $\ell(y,z)=1$ for $y\neq z$, and a predictor is called a *classifier*. Its risk $R(f)=P(f(X)\neq Y)$ is the
   probability of an error.
:::

This is the decision problem of {prf:ref}`def-decision-problem` for the parameter $Y$, the observation $X$, and the distribution of $Y$ as the prior distribution. The next two theorems determine the Bayes predictors in the two cases and the excess risk of the other predictors.

:::{prf:theorem} Regression function
:label: thm-regression-function

Let $\mathcal{Y}=\mathbb{R}$ and $\mathbb{E}(Y^2)<\infty$, and let $m\colon\mathcal{X}\to\mathbb{R}$ be a measurable function with $\mathbb{E}(Y\mid X)=m(X)$. For the squared loss and every measurable function $f\colon\mathcal{X}\to\mathbb{R}$
$$
R(f)=\mathbb{E}\big((Y-m(X))^2\big)+\mathbb{E}\big((f(X)-m(X))^2\big) .
$$
So $m$ is a Bayes predictor, and the Bayes predictors are the functions that are equal to $m$ $P_X$-almost everywhere. The function $m$ is called the *regression function*.
:::

:::{prf:proof}
By {prf:ref}`thm-conditional-expectation-projection`(2) $m(X)$ is square integrable, and $Y-m(X)$ is orthogonal to all square integrable functions of $X$. If $f(X)$ is square integrable, then $Y-m(X)$ is orthogonal to $m(X)-f(X)$, and the equation follows. If $f(X)$ is not
square integrable, then neither are $f(X)-m(X)$ and $Y-f(X)$, and both sides are $\infty$.
:::

:::{prf:definition} Conditional probabilities of the classes
:label: def-conditional-class-probabilities

Let $\mathcal{Y}$ be a finite set of classes. The *conditional probabilities of the classes* are measurable functions $\eta_k\colon\mathcal{X}\to[0,1]$ for $k\in\mathcal{Y}$ with $P(Y=k\mid X)=\eta_k(X)$ almost surely for every $k$ and with $\sum_k\eta_k=1$.
:::

By {prf:ref}`prop-conditional-expectation-given-a-map` there are such functions, and each of them is unique up to equality $P_X$-almost everywhere.

:::{prf:theorem} Bayes classifier
:label: thm-bayes-classifier

Let $\mathcal{Y}$ be a finite set of classes with the conditional probabilities $\eta_k$.

1. For every classifier $f$ we have $R(f)=1-\mathbb{E}\big(\eta_{f(X)}(X)\big)$. So $R^{*}=1-\mathbb{E}\big(\max_k\eta_k(X)\big)$, and $f$ is a Bayes predictor if and only if $\eta_{f(x)}(x)=\max_k\eta_k(x)$ for $P_X$-almost every $x$.
1. Let $\mathcal{Y}=\{0,1\}$ and $\eta=\eta_1$. Then $f^{*}(x)=1$ for $\eta(x)\geq\frac12$ and $f^{*}(x)=0$ for $\eta(x)<\frac12$ defines a Bayes predictor, and for every classifier $f$

   $$
   R(f)-R^{*}=\mathbb{E}\big(|2\eta(X)-1|\,1_{\{f(X)\neq f^{*}(X)\}}\big) .
   $$

1. Let $\mathcal{Y}=\{0,1\}$, let $g\colon\mathcal{X}\to\mathbb{R}$ be a measurable function, and let $f(x)=1$ for $g(x)\geq\frac12$ and $f(x)=0$ for $g(x)<\frac12$. Then $R(f)-R^{*}\leq2\,\mathbb{E}\big(|\eta(X)-g(X)|\big)$.
:::

:::{prf:proof}
(1) We have
$$
\begin{aligned}
P(f(X)=Y)&=\sum_kP\big(f(X)=k,\,Y=k\big)\\
&=\sum_k\mathbb{E}\big(1_{\{f(X)=k\}}\eta_k(X)\big)=\mathbb{E}\big(\eta_{f(X)}(X)\big) .
\end{aligned}
$$
This is at most $\mathbb{E}(\max_k\eta_k(X))$, with equality if and only if $\eta_{f(X)}(X)=\max_k\eta_k(X)$ almost surely. Let the classes be ordered. Then the map that takes $x$ to the smallest class $k$ with the largest $\eta_k(x)$ is measurable, and equality holds for it.

(2) By (1) $R(f)-R^{*}=\mathbb{E}\big(\eta_{f^{*}(X)}(X)-\eta_{f(X)}(X)\big)$. The difference is $0$ if $f(X)=f^{*}(X)$, and $|\eta(X)-(1-\eta(X))|$ otherwise.

(3) If $f(x)\neq f^{*}(x)$, then $\frac12$ lies between $g(x)$ and $\eta(x)$, or is one of them, and so $|2\eta(x)-1|=2|\eta(x)-\frac12|\leq2|\eta(x)-g(x)|$. The claim follows from (2).
:::

(sec-erm-empirical-risk)=
## Empirical risk

:::{prf:definition} Empirical risk and its minimisers
:label: def-empirical-risk

Let $(X_1,Y_1),\dots,(X_n,Y_n)$ be a sample. The *empirical risk* of a predictor $f$ is
$$
R_n(f)=\frac1n\sum_{i=1}^n\ell(Y_i,f(X_i)) .
$$
Let $H$ be a nonempty set of predictors. An *empirical risk minimiser* in $H$ is an element $\hat f\in H$, depending on the sample, with $R_n(\hat f)=\inf_{f\in H}R_n(f)$.
:::

For a fixed predictor $f$ we have $\mathbb{E}(R_n(f))=R(f)$, and $R_n(f)\to R(f)$ almost surely for $n\to\infty$ by the strong law of large numbers ({prf:ref}`thm-strong-law-of-large-numbers` and {prf:ref}`thm-strong-law-infinite-mean`). This does not hold for a predictor that depends on the
sample. Let $\hat f$ be an empirical risk minimiser in a finite set $H$. Then $\mathbb{E}(R_n(\hat f))\leq\mathbb{E}(R_n(f))=R(f)$ for every $f\in H$, and so $\mathbb{E}(R_n(\hat f))\leq\min_HR\leq\mathbb{E}(R(\hat f))$. So in the mean the smallest empirical risk is not larger than the risk of the
chosen predictor.

:::{prf:proposition} Approximation error and estimation error
:label: prop-approximation-and-estimation-error

Let $H$ be a nonempty set of predictors with $R(f)<\infty$ for all $f\in H$, let $\varepsilon\geq0$, and let $\hat f\in H$ with $R_n(\hat f)\leq\inf_{f\in H}R_n(f)+\varepsilon$. Then
$$
R(\hat f)-R^{*}\leq\Big(\inf_{f\in H}R(f)-R^{*}\Big)+2\sup_{f\in H}|R_n(f)-R(f)|+\varepsilon .
$$
:::

:::{prf:proof}
Let $\Delta$ be the supremum on the right side, and let $f\in H$. Then $R(\hat f)\leq R_n(\hat f)+\Delta\leq R_n(f)+\varepsilon+\Delta\leq R(f)+\varepsilon+2\Delta$. We take the infimum over $f\in H$.
:::

The number $\inf_HR-R^{*}$ is the *approximation error* of the class $H$, and $R(\hat f)-\inf_HR$ is the *estimation error*. For a larger class the first one is smaller, but the bound for the second one is larger.

:::{prf:theorem} Finite classes
:label: thm-finite-classes-of-predictors

Let $H$ be a finite set of $N\geq1$ predictors, and let the loss function have values in $[0,1]$. Let $\hat f$ be an empirical risk minimiser in $H$, the first one in a fixed order of $H$.

1. Let $0<\delta<1$. With a probability of at least $1-\delta$

   $$
   \begin{aligned}
   \max_{f\in H}|R_n(f)-R(f)|&\leq\sqrt{\frac{\log(2N/\delta)}{2n}}\qquad\text{and}\\
   R(\hat f)&\leq\min_{f\in H}R(f)+\sqrt{\frac{2\log(2N/\delta)}n} .
   \end{aligned}
   $$

1. $\mathbb{E}\big(R(\hat f)\big)\leq\min_{f\in H}R(f)+\sqrt{\dfrac{\log N}{2n}}$.
1. Let the loss have only the values $0$ and $1$, and let $\min_HR=0$. Then $P(R(\hat f)>\varepsilon)\leq N(1-\varepsilon)^n\leq Ne^{-n\varepsilon}$ for $0<\varepsilon<1$.
:::

:::{prf:proof}
(1) Let $c>0$. By Hoeffding's inequality ({prf:ref}`thm-hoeffding-inequality`) $P(|R_n(f)-R(f)|\geq c)\leq2e^{-2nc^2}$ for every $f\in H$. So the probability that the maximum is at least $c$ is at most $2Ne^{-2nc^2}$. This is $\delta$ for $c=\sqrt{\log(2N/\delta)/(2n)}$. The second inequality
follows from {prf:ref}`prop-approximation-and-estimation-error`, since $2c=\sqrt{2\log(2N/\delta)/n}$.

(2) Let $Z_f=R(f)-R_n(f)$ and $M=\max_{f\in H}Z_f$. Let $f_0\in H$ with $R(f_0)=\min_HR$. Since $R_n(\hat f)\leq R_n(f_0)$, we have $R(\hat f)\leq R_n(f_0)+M$, and so $\mathbb{E}(R(\hat f))\leq R(f_0)+\mathbb{E}(M)$. For $N=1$ we have $\mathbb{E}(M)=0$. Let $N\geq2$ and $t>0$. The variable $Z_f$ is the
sum of the $n$ independent variables $\frac1n\big(R(f)-\ell(Y_i,f(X_i))\big)$ with the expectation $0$, each of which has values in an interval of the length $\frac1n$. By Hoeffding's lemma ({prf:ref}`lem-hoeffding-lemma`) $\mathbb{E}(e^{tZ_f})\leq e^{t^2/(8n)}$. By Jensen's
inequality ({prf:ref}`thm-conditional-jensen`(2) for the trivial $\sigma$-algebra)
$$
e^{t\,\mathbb{E}(M)}\leq\mathbb{E}(e^{tM})\leq\sum_{f\in H}\mathbb{E}(e^{tZ_f})\leq N\,e^{t^2/(8n)} ,
$$
that is, $\mathbb{E}(M)\leq\frac{\log N}t+\frac t{8n}$. For $t=\sqrt{8n\log N}$ the right side is $\sqrt{\log N/(2n)}$.

(3) We have $R_n(\hat f)\leq R_n(f_0)=0$ almost surely. If $R(f)>\varepsilon$, then $P(R_n(f)=0)=(1-R(f))^n\leq(1-\varepsilon)^n$. So the probability that some $f\in H$ has $R(f)>\varepsilon$ and $R_n(f)=0$ is at most $N(1-\varepsilon)^n$. The last inequality follows from $1-\varepsilon\leq e^{-\varepsilon}$.
:::

So about $\frac{\log N}{\varepsilon^2}$ observations are enough to find a predictor whose risk is within $\varepsilon$ of the smallest one in the class, up to a constant factor. The bounds do not depend on the distribution of $(X,Y)$.

:::{prf:definition} Regularised empirical risk
:label: def-regularised-empirical-risk

Let $H$ be a nonempty set of predictors, let $\Lambda\colon H\to[0,\infty]$ be a function that is not constant $\infty$, the *penalty*, and let $\lambda>0$. The *regularised empirical risk* of $f\in H$ is
$$
R_n(f)+\lambda\,\Lambda(f) .
$$
:::

If $\hat f$ has the smallest regularised empirical risk in $H$, then it also has the smallest empirical risk among the $f\in H$ with $\Lambda(f)\leq\Lambda(\hat f)$. So a penalty acts as a restriction of the class. The value of $\lambda$ balances the fit to the sample against the size of the
penalty. For a model with the predictors $f_w$ for $w\in\mathbb{R}^d$ let the conditional distribution of $Y$ given $X=x$ be $N(f_w(x),v)$ with a known $v>0$, and let $N(0,sI)$ with $s>0$ be the prior distribution of $w$, where $I$ is the identity matrix. Then the maximum a posteriori estimates of $w$
({prf:ref}`def-maximum-a-posteriori-estimate`) are the minimisers of
$$
\frac1n\sum_{i=1}^n\big(Y_i-f_w(X_i)\big)^2+\frac v{ns}\,|w|^2 ,
$$
a regularised empirical risk for the squared loss.

(sec-erm-overfitting)=
## Overfitting

:::{prf:theorem} Bias and variance
:label: thm-bias-variance-decomposition

Let $\mathcal{Y}=\mathbb{R}$, $\mathbb{E}(Y^2)<\infty$, and let $m$ be the regression function. Let $D$ be a random variable with values in a measurable space $\mathcal{D}$ that is independent of $(X,Y)$, for example a sample. Let $(u,x)\mapsto\hat f_u(x)$ be a measurable function
$\mathcal{D}\times\mathcal{X}\to\mathbb{R}$ with $\mathbb{E}(\hat f_D(X)^2)<\infty$, and let $\bar f(x)=\mathbb{E}(\hat f_D(x))$, where this exists. Then
$$
\begin{aligned}
\mathbb{E}\big((Y-\hat f_D(X))^2\big)={}&\mathbb{E}\big((Y-m(X))^2\big)+\mathbb{E}\big((\bar f(X)-m(X))^2\big)\\
&{}+\mathbb{E}\big((\hat f_D(X)-\bar f(X))^2\big) .
\end{aligned}
$$
:::

:::{prf:proof}
For every $u$ the function $\hat f_u$ is a predictor, and by {prf:ref}`thm-regression-function` its risk is $\mathbb{E}((Y-m(X))^2)+\mathbb{E}((\hat f_u(X)-m(X))^2)$. Since $D$ is independent of $(X,Y)$, we can integrate this over the distribution of $D$. It remains to compute
$\mathbb{E}((\hat f_D(X)-m(X))^2)$. By Fubini's theorem $\hat f_D(x)$ is square integrable for $P_X$-almost every $x$, and for these $x$
$$
\mathbb{E}\big((\hat f_D(x)-m(x))^2\big)=\operatorname{Var}(\hat f_D(x))+(\bar f(x)-m(x))^2
$$
by {prf:ref}`prop-rules-for-variance`(4). We integrate over the distribution of $X$.
:::

The three terms are the *noise*, which no predictor can avoid, the squared *bias*, and the *variance* of the method. A method with many free parameters can have a small bias and a large variance, as in the second part of the next example.

:::{prf:example} Overfitting
:label: ex-overfitting

1. Let $\mathcal{Y}=\{0,1\}$, let $Y=1$ almost surely, and let $P(X=x)=0$ for every $x\in\mathcal{X}$, where the sets with one element are measurable. Consider the classifier that memorises the sample: $\hat f(x)=Y_i$ if $x=X_i$ for some $i$, and $\hat f(x)=0$ for all other $x$. Its
   empirical risk is $0$ almost surely, and its risk is $1$, the largest possible one. The Bayes risk is $0$.
1. Let $X$ be uniformly distributed on $[0,1]$, and let $Y$ be independent of $X$ with $\mathbb{E}(Y)=0$ and $\operatorname{Var}(Y)=v>0$. For the squared loss the Bayes predictor is $0$, with the risk $v$. Let $n=2$, and let $\hat f$ be the polynomial of degree at most $1$ whose graph contains the
   two points of the sample. Its empirical risk is $0$, but $\mathbb{E}(R(\hat f))=\infty$.
:::

:::{prf:proof}
(1) Almost surely $Y_1=\dots=Y_n=1$, and then the empirical risk is $0$. For every value of the sample $\hat f$ has the value $0$ outside the finite set $\{X_1,\dots,X_n\}$, which is a null set for $P_X$. So its risk is $P(Y\neq0)=1$.

(2) Almost surely $X_1\neq X_2$. For $x_1\neq x_2$ and a fixed $x$ the value of the polynomial is $\frac{x-x_2}{x_1-x_2}Y_1+\frac{x-x_1}{x_2-x_1}Y_2$, with the expectation $0$ and the variance $v\,\frac{(x-x_1)^2+(x-x_2)^2}{(x_1-x_2)^2}$. The integral of $(x-x_1)^2$ over $[0,1]$ is at least
$\frac1{12}$. So by {prf:ref}`thm-regression-function` and Tonelli's theorem $\mathbb{E}(R(\hat f))\geq v+\frac v6\,\mathbb{E}\big((X_1-X_2)^{-2}\big)$. This is $\infty$, since $\int_0^1\int_0^1(x_1-x_2)^{-2}\,dx_1\,dx_2=\infty$.
:::

:::{prf:theorem} No free lunch theorem
:label: thm-no-free-lunch

Let $n\geq1$, and let $\mathcal{X}$ be a measurable space that contains $2n$ different points whose sets $\{x\}$ are measurable. Let $\mathcal{Y}=\{0,1\}$. For every $u\in(\mathcal{X}\times\mathcal{Y})^n$ let $\hat f_u$ be a classifier such that $(u,x)\mapsto\hat f_u(x)$ is measurable. Then there are a random
variable $X$ with values in $\mathcal{X}$ and a measurable function $g\colon\mathcal{X}\to\{0,1\}$ such that for $Y=g(X)$ and a sample $D=((X_1,Y_1),\dots,(X_n,Y_n))$ the following hold: the risk of $g$ is $0$, and
$$
\mathbb{E}\big(R(\hat f_D)\big)\geq\frac14\qquad\text{and}\qquad P\Big(R(\hat f_D)\geq\frac18\Big)\geq\frac17 .
$$
:::

:::{prf:proof}
Let $C\subseteq\mathcal{X}$ be a set of $2n$ points as in the theorem. Let $X,X_1,\dots,X_n$ be independent and uniformly distributed on $C$. Let $G$ be independent of them and uniformly distributed on the finite set of all functions $C\to\{0,1\}$, each of which we extend by $0$ to $\mathcal{X}$. So the
values $G(x)$ for $x\in C$ are independent with $P(G(x)=0)=P(G(x)=1)=\frac12$. Let $D=((X_1,G(X_1)),\dots,(X_n,G(X_n)))$. Consider fixed values of $X,X_1,\dots,X_n$ with $X\notin\{X_1,\dots,X_n\}$. Then $\hat f_D(X)$ depends only on the values of $G$ at the points $X_1,\dots,X_n$, and so it is
independent of $G(X)$. Hence $\hat f_D(X)\neq G(X)$ with the probability $\frac12$. Therefore
$$
\begin{aligned}
P\big(\hat f_D(X)\neq G(X)\big)&\geq\tfrac12P\big(X\notin\{X_1,\dots,X_n\}\big)=\tfrac12\Big(1-\frac1{2n}\Big)^n\\
&\geq\tfrac12\Big(1-\frac n{2n}\Big)=\tfrac14 .
\end{aligned}
$$
The left side is the mean over all functions $g\colon C\to\{0,1\}$ of the numbers $\mathbb{E}(R(\hat f_D))$ for $Y=g(X)$. So for some $g$ this number is at least $\frac14$. Let $Z=R(\hat f_D)\in[0,1]$ for this $g$, and let $q=P(Z\geq\frac18)$. Then $\frac14\leq\mathbb{E}(Z)\leq q+\frac18(1-q)$, and so
$q\geq\frac17$.
:::

Now let $\mathcal{X}$ have infinitely many points $x$ whose sets $\{x\}$ are measurable. Then for no $n$ is there a method that from $n$ observations finds, for all distributions for which some classifier makes no error, a classifier with a risk less than $\frac18$ with a probability of more than $\frac67$. By {prf:ref}`thm-finite-classes-of-predictors`(3)
empirical risk minimisation does this if the function $g$ is known to belong to a given finite class and $n$ is large enough.

:::{prf:proposition} Selection by validation
:label: prop-selection-by-validation

Let the loss function have values in $[0,1]$. Let $D$ be a random variable that is independent of the sample $(X_1,Y_1),\dots,(X_k,Y_k)$, and let $f_1,\dots,f_N$ be predictors that depend measurably on $D$, in the sense that $f_j=f_j(D,\cdot)$ for measurable functions $f_j$ of two variables. Let $\hat\jmath$ be
the smallest index $j$ for which the empirical risk $R_k(f_j)$ on the sample is smallest. For $0<\delta<1$ we have with a probability of at least $1-\delta$
$$
R(f_{\hat\jmath})\leq\min_{1\leq j\leq N}R(f_j)+\sqrt{\frac{2\log(2N/\delta)}k} .
$$
Here $R(f_j)$ is the risk of the predictor $f_j(u,\cdot)$ for the value $u$ of $D$.
:::

:::{prf:proof}
For every fixed value $u$ of $D$ this is {prf:ref}`thm-finite-classes-of-predictors`(1) for the predictors $f_j(u,\cdot)$. Since $D$ and the sample are independent, the claim follows by integration over the distribution of $D$.
:::

In practice $D$ is another part of the data, the training sample, from which $N$ predictors are computed by different methods or with different penalties. The second part, the validation sample, is used only for the choice among them. The empirical risk of the chosen predictor on the validation sample is in
general again too small in the mean. For an unbiased estimate of its risk one needs a third sample, the test sample.

(sec-erm-convex-surrogates)=
## Convex surrogate losses

For classification with two classes the empirical risk is not a convex function of a parameter, and its minimisation can be difficult. One replaces the loss by a convex function.

:::{prf:definition} Surrogate risk
:label: def-surrogate-risk

Let $\mathcal{Y}=\{-1,1\}$, and let $\varphi\colon\mathbb{R}\to[0,\infty)$ be a Borel measurable function, the *surrogate loss*. For a measurable function $g\colon\mathcal{X}\to\mathbb{R}$ let $c_g$ be the classifier with $c_g(x)=1$ if $g(x)\geq0$, and $c_g(x)=-1$ if
$g(x)<0$. The *surrogate risk* of $g$ is
$$
R_\varphi(g)=\mathbb{E}\big(\varphi(Y\,g(X))\big)\in[0,\infty] ,
$$
and $R_\varphi^{*}$ is the infimum of $R_\varphi(g)$ over all measurable functions $g\colon\mathcal{X}\to\mathbb{R}$.
:::

We write $R(c_g)$ and $R^{*}$ for the risk and the Bayes risk in classification, and $\eta=\eta_1$ for the conditional probability of the class $1$ ({prf:ref}`def-conditional-class-probabilities`).

:::{prf:theorem} Calibration of convex surrogate losses
:label: thm-calibration-of-convex-surrogates

Let $\varphi\colon\mathbb{R}\to[0,\infty)$ be a convex function that is differentiable at $0$ with $\varphi'(0)<0$. For $0\leq t\leq1$ and $a\in\mathbb{R}$ let
$$
C_t(a)=t\,\varphi(a)+(1-t)\,\varphi(-a)\qquad\text{and}\qquad H(t)=\inf_{a\in\mathbb{R}}C_t(a) ,
$$
and let $\psi(r)=\varphi(0)-H\big(\frac{1+r}2\big)$ for $0\leq r\leq1$.

1. If $t\neq\frac12$ and $a$ is a minimiser of $C_t$, then $a(2t-1)>0$. So if $g$ is a measurable function such that $g(x)$ is a minimiser of $C_{\eta(x)}$ for $P_X$-almost every $x$, then $c_g$ is a Bayes predictor for classification.
1. The function $\psi$ is convex and increasing with $\psi(0)=0$ and $\psi(r)>0$ for $r>0$. For every measurable function $g\colon\mathcal{X}\to\mathbb{R}$ with $R_\varphi(g)<\infty$

   $$
   \psi\big(R(c_g)-R^{*}\big)\leq R_\varphi(g)-R_\varphi^{*} .
   $$

1. If $R_\varphi(g_n)\to R_\varphi^{*}$ for a sequence of measurable functions, then $R(c_{g_n})\to R^{*}$.
:::

:::{prf:proof}
(1) The function $C_t$ is convex with $C_t(0)=\varphi(0)$ and $C_t'(0)=(2t-1)\varphi'(0)$. So $C_t(a)\geq\varphi(0)+(2t-1)\varphi'(0)\,a$ for all $a$ ({prf:ref}`prop-support-lines`(1)), and
$$
C_t(a)\geq\varphi(0)\qquad\text{if }a(2t-1)\leq0 . \tag{$*$}
$$
For $t\neq\frac12$ the derivative at $0$ is not $0$, and so $H(t)<\varphi(0)$. This gives the first claim. If $\eta(x)\neq\frac12$, then $c_g(x)$ is therefore the more probable class, and the second claim follows from {prf:ref}`thm-bayes-classifier`(1).

(2) For fixed $a$ the function $t\mapsto C_t(a)$ is affine. So $H$ is concave, as an infimum of affine functions, and $\psi$ is convex. By $(*)$ for $t=\frac12$ we have $H(\frac12)=\varphi(0)$, hence $\psi(0)=0$. For $r>0$ we have seen that $\psi(r)>0$. A convex function on $[0,1]$ with the value $0$ at $0$ and
nonnegative values is increasing. Since $H(t)=H(1-t)$, we have $\varphi(0)-H(t)=\psi(|2t-1|)$ for all $t$.

Since $P(Y=1\mid X)=\eta(X)$, we have $R_\varphi(g)=\mathbb{E}\big(C_{\eta(X)}(g(X))\big)$ for every $g$. We show that $R_\varphi^{*}=\mathbb{E}(H(\eta(X)))$. The inequality $\geq$ is clear. The function $\varphi$ is continuous ({prf:ref}`thm-convex-one-sided-derivatives`(3)), and so $H(t)$ is the infimum of
$C_t(a)$ over the rational numbers $a$. Let $\varepsilon>0$, and let $a_1,a_2,\dots$ be all rational numbers. Let $g(x)=a_j$ for the smallest $j$ with $C_{\eta(x)}(a_j)\leq H(\eta(x))+\varepsilon$. This function is measurable, and $R_\varphi(g)\leq\mathbb{E}(H(\eta(X)))+\varepsilon$.

Let $c^{*}$ be the Bayes classifier with $c^{*}(x)=1$ if and only if $\eta(x)\geq\frac12$, and let $W=\{x:c_g(x)\neq c^{*}(x)\}$. For $x\in W$ we have $g(x)(2\eta(x)-1)\leq0$. So by $(*)$
$$
C_{\eta(x)}(g(x))-H(\eta(x))\geq1_W(x)\,\psi(|2\eta(x)-1|)=\psi\big(1_W(x)\,|2\eta(x)-1|\big) .
$$
Let $V=1_W(X)\,|2\eta(X)-1|$. Its expectation is $R(c_g)-R^{*}$ by {prf:ref}`thm-bayes-classifier`(2), and the last inequality gives $R_\varphi(g)-R_\varphi^{*}\geq\mathbb{E}(\psi(V))$. It remains to show that $\mathbb{E}(\psi(V))\geq\psi(\mathbb{E}(V))$. For every real number $a$ we have $\psi(r)\geq\varphi(0)-C_{(1+r)/2}(a)$
for all $r\in[0,1]$, and the right side is an affine function of $r$. So $\mathbb{E}(\psi(V))\geq\varphi(0)-C_{(1+\mathbb{E}(V))/2}(a)$, and the supremum of the right side over $a$ is $\psi(\mathbb{E}(V))$.

(3) Let $r>0$. If $R(c_{g_n})-R^{*}\geq r$, then $R_\varphi(g_n)-R_\varphi^{*}\geq\psi(r)>0$ by (2). This holds only for finitely many $n$.
:::

For the exponential loss $\varphi(a)=e^{-a}$ we have $H(t)=2\sqrt{t(1-t)}$ and $\psi(r)=1-\sqrt{1-r^2}\geq\frac{r^2}2$. For the hinge loss $\varphi(a)=\max(0,1-a)$ we have $H(t)=2\min(t,1-t)$ and $\psi(r)=r$, and so $R(c_g)-R^{*}\leq R_\varphi(g)-R_\varphi^{*}$. For the squared loss
$\varphi(a)=(1-a)^2$ we have $H(t)=4t(1-t)$ and $\psi(r)=r^2$. For the logistic loss $\varphi(a)=\log(1+e^{-a})$ the minimiser of $C_t$ for $0<t<1$ is $\log\frac t{1-t}$, and $H(t)=-t\log t-(1-t)\log(1-t)$ is the entropy of $Y$ for $P(Y=1)=t$.

(sec-erm-nearest-neighbour)=
## The nearest neighbour

:::{prf:definition} Rule of the nearest neighbour
:label: def-nearest-neighbour-rule

Let $\mathcal{X}$ be a separable metric space with the metric $d$ and the $\sigma$-algebra of the Borel sets, and let $\mathcal{Y}$ be a finite set of classes. For a sample $(X_1,Y_1),\dots,(X_n,Y_n)$ and $x\in\mathcal{X}$ let $J_n(x)$ be the smallest index $i\leq n$ for
which $d(x,X_i)$ is smallest. The *rule of the nearest neighbour* predicts for $x$ the class $Y_{J_n(x)}$.
:::

:::{prf:theorem} Cover–Hart theorem
:label: thm-cover-hart

Let $\mathcal{X}$ be a separable metric space, and let $\mathcal{Y}$ be a set of $K\geq2$ classes with the conditional probabilities $\eta_k$. Suppose that $P_X$-almost every $x\in\mathcal{X}$ has the property that all the functions $\eta_k$ are continuous at $x$, or that $P_X(\{x\})>0$. Then the probability $P(Y_{J_n(X)}\neq Y)$ of
an error of the rule of the nearest neighbour converges for $n\to\infty$ to
$$
R_\infty=1-\mathbb{E}\Big(\sum_{k\in\mathcal{Y}}\eta_k(X)^2\Big),\qquad\text{and}\qquad R^{*}\leq R_\infty\leq R^{*}\Big(2-\frac K{K-1}\,R^{*}\Big) ,
$$
where $R^{*}$ is the Bayes risk. In particular $R_\infty\leq2R^{*}$.
:::

:::{prf:proof}
*The nearest neighbour converges to $X$.* Let $S$ be the set of the $x\in\mathcal{X}$ such that $P_X$ is positive on every open ball with the centre $x$. Since $\mathcal{X}$ has a countable base of open sets, the complement of $S$ is the union of countably many open null sets, and so $P_X(S)=1$. For $x\in S$
and $\varepsilon>0$ the probability that $d(x,X_i)\geq\varepsilon$ for all $i\leq n$ is $(1-P_X(B(x,\varepsilon)))^n\to0$. Since $\min_{i\leq n}d(x,X_i)$ is decreasing in $n$, it converges to $0$ almost surely. The variable $X$ is independent of the sample. So by Fubini's theorem $d(X,X_{J_n(X)})\to0$ almost
surely.

*The limit.* Let $J=J_n(X)$, which is a function of $X,X_1,\dots,X_n$. By the independence of the pairs, $P(Y=k,\,Y_i=k\mid X,X_1,\dots,X_n)=\eta_k(X)\,\eta_k(X_i)$ for all $i$ and $k$. We multiply by $1_{\{J=i\}}$ and add over $i$. So
$$
P(Y_J=Y)=\sum_{k\in\mathcal{Y}}\mathbb{E}\big(\eta_k(X)\,\eta_k(X_J)\big) .
$$
We show that $\eta_k(X_J)\to\eta_k(X)$ almost surely for $n\to\infty$. Almost surely $X_J\to X$, and so this holds if all the $\eta_k$ are continuous at $X$. If $P_X(\{x\})>0$, then almost surely $X_i=x$ for some $i$, and so $X_{J_n(x)}=x$ for all large $n$. By Fubini's theorem the claim
follows also in this case. By the dominated convergence theorem $P(Y_J=Y)\to\sum_k\mathbb{E}(\eta_k(X)^2)$.

*The inequalities.* Let $x\in\mathcal{X}$, and let $r=1-\max_k\eta_k(x)$. Then $\sum_k\eta_k(x)^2\leq\max_k\eta_k(x)=1-r$. On the other hand let $k_0$ be a class with the largest conditional probability $1-r$. The other $K-1$ conditional probabilities have the sum $r$, and by the
Cauchy–Schwarz inequality the sum of their squares is at least $\frac{r^2}{K-1}$. Hence
$$
r\leq1-\sum_{k\in\mathcal{Y}}\eta_k(x)^2\leq1-(1-r)^2-\frac{r^2}{K-1}=2r-\frac K{K-1}\,r^2 .
$$
Let $r(X)$ be the random variable with these values. By {prf:ref}`thm-bayes-classifier`(1) $\mathbb{E}(r(X))=R^{*}$, and $\mathbb{E}(r(X)^2)\geq(R^{*})^2$. We take the expectations.
:::

So for a large sample the probability of an error of this rule is at most about twice the smallest possible one, although the rule uses only one observation for each prediction. The hypothesis holds if all $\eta_k$ are continuous, and also if $P_X$ is concentrated on a countable set.

% history

The first rule of the type of the nearest neighbour appears to be that of Fix and Hodges, which
takes the most frequent class among several nearest neighbours, and whose consistency they proved;
this is reported by Cover and Hart (p. 22 of {cite}`CoverHart1967`). Cover and Hart's paper of
1967 introduces the bounds for the rule of the nearest neighbour, for two classes and for finitely
many classes {cite:p}`CoverHart1967`.

Vapnik and Chervonenkis's paper of 1971 bounds the probability of a large deviation between the
relative frequencies and the probabilities of the events of a class, for all these events at the
same time (Theorem 2 of {cite}`VapnikChervonenkis1971`). Boucheron, Bousquet, and Lugosi's survey
credits Vapnik and Chervonenkis with the use of such uniform bounds in classification (p. 329 of
{cite}`BoucheronBousquetLugosi2005`). Ehrenfeucht, Haussler, Kearns, and Valiant's paper of 1989
gives a lower bound for the number of examples that every learning algorithm needs, by means of
distributions for which the values of the function at unseen points are random
{cite:p}`EhrenfeuchtHausslerKearnsValiant1989`. The proof of the no free lunch theorem on this
page uses the same idea in its simplest form.

Zhang proved an inequality between the excess risk of a classifier and the excess surrogate risk,
with a power of the latter, under a condition on the function $H$; the survey of Boucheron,
Bousquet, and Lugosi states it (pp. 334–335 of {cite}`BoucheronBousquetLugosi2005`). Bartlett,
Jordan, and McAuliffe's paper of 2006 characterises the convex surrogate losses for which the
minimisation of the surrogate risk leads to the Bayes risk, and proves the inequality with the
function $\psi$ {cite:p}`BartlettJordanMcAuliffe2006`. The survey of 2005 presents the theory of
classification by empirical risk minimisation, with the inequality for the excess risk, convex
losses, and the selection of models {cite:p}`BoucheronBousquetLugosi2005`. The bound for the mean
of a maximum of finitely many variables is in the book of Boucheron, Lugosi, and Massart (Theorem
2.5 of {cite}`BoucheronLugosiMassart2013`).

The book of Bishop and Bishop treats the squared loss, the regression function, the decomposition
into bias, variance, and noise, and the rule of the largest conditional probability in the context
of neural networks (Sections 4.2, 4.3, and 5.2 of {cite}`BishopBishop2024`).

% formalisation-note

The formalisation links on this page point to Tau Ceti, except for the regression function, for which there are links to Mathlib: to the conditional expectation as an orthogonal projection, in the files `ConditionalExpectation/CondexpL2.lean` and `ConditionalExpectation/Basic.lean` of the directory
`Mathlib/MeasureTheory/Function` (by Rémy Degenne), and to the conditional variance, in the file `Mathlib/Probability/CondVar.lean` (by Yaël Dillies). In Tau Ceti the files on classification with two classes are in the directory
`TauCeti/Statistics/Learning`. In its subdirectory `Risk` these are `Basic.lean` (by Claude), `RegressionFunction.lean` and `BayesClassifier.lean` (by Codex), and `Calibration.lean` (by the Tau Ceti contributors). The inequality of
{prf:ref}`thm-cover-hart` is in `NearestNeighbor/CoverHart.lean` (by Claude). The directory `TauCeti/Statistics/PACBayes` has the risk for a general loss function in `Risk.lean` and the sub-Gaussian bound for the empirical risk in `Hoeffding.lean` (both by Claude). Three files of the
directory `TauCeti/Probability` are used as well: `Concentration/SubgaussianTail.lean` (by Codex) for the probability that the maximum of finitely many sub-Gaussian variables is large, `Moments/SubGamma.lean` for the expectation of such a maximum,
and `Moments/Variance.lean` for the mean squared error (both by the Tau Ceti contributors). The rule of the nearest neighbour itself was not found in the two libraries at these commits.
