(sec-shannon-entropy)=
# Shannon entropy

The Shannon entropy of a random variable with countably many values is a number that measures how uncertain its value is. It is zero if the
value is certain, and among the variables with a given finite number of values it is largest if all values are equally probable. For
example, the result of a throw of a fair die has the entropy $\log6$, and the result of $n$ independent tosses of a fair coin has the
entropy $n\log2$. The conditional entropy of one variable given another one is the uncertainty that remains on average when the value of the
second variable is known, and the entropy of a pair is the entropy of one variable plus the conditional entropy of the other one. A variable
with integer values has a finite entropy if it has a finite variance, and the variance gives an explicit bound.

This page contains, as its main results, Gibbs's inequality, which compares two probability distributions or two densities
({prf:ref}`thm-gibbs-inequality`); the rules for the entropy, among them the chain rule, the behaviour under maps, subadditivity, and bounds
for the binary entropy ({prf:ref}`prop-shannon-entropy`); the fact that a normal distribution has the largest differential entropy among the
distributions with a density and with a given covariance matrix ({prf:ref}`lem-gaussian-maximal-entropy`); and the bounds for the entropy of
an integer-valued random variable by its variance and by its second moment ({prf:ref}`prop-entropy-of-an-integer-variable`).

It also contains the definition of the entropy, the joint entropy, the conditional entropy, and the binary entropy
({prf:ref}`def-shannon-entropy`), with examples ({prf:ref}`ex-shannon-entropy`); bounds for the entropy of a sum of vectors with random
signs ({prf:ref}`prop-entropy-of-random-signed-sums`); the entropy of a variable of which only the values in a given set are revealed
({prf:ref}`lem-entropy-of-a-restricted-value`); the definition of the differential entropy ({prf:ref}`def-differential-entropy`); the lemma
that the entropy of an integer-valued variable is the differential entropy of its sum with an independent uniformly distributed variable
({prf:ref}`lem-integer-variable-with-uniform-noise`); a bound for the entropy of the exceptional values of an integer-valued variable
({prf:ref}`prop-entropy-of-exceptional-values`); and examples that show how sharp the bounds are
({prf:ref}`ex-entropy-of-integer-variables`).

**Conventions.** Logarithms are natural, so that entropies are measured in nats. For $t\geq0$ we put

$$
\varphi(t)=-t\log t\quad(t>0),\qquad\varphi(0)=0 .
$$

The function $\varphi$ is continuous on $[0,\infty)$, since $0\leq-t\log t=2t\log(1/\sqrt t)\leq2\sqrt t$ for $0<t\leq1$. On $[0,1]$ it has
values $\geq0$, and there it vanishes only at $0$ and at $1$. The inequality $\log t\leq t-1$ for $t>0$, with equality only for $t=1$, is
{prf:ref}`prop-convex-elementary-functions`(1) at the point $\log t$. Sums of families of numbers in $[0,\infty]$ are the suprema of their
finite partial sums, and $0\cdot\infty=0$. If $k$ is a measurable function with values in $\mathbb{R}$ on a measure space with the measure
$\mu$, if $k^+$ and $k^-$ are its positive and its negative part, and if one of the numbers $\int k^+\,d\mu$ and $\int k^-\,d\mu$ is finite,
then we put $\int k\,d\mu=\int k^+\,d\mu-\int k^-\,d\mu\in[-\infty,\infty]$. For integrable functions this is the usual integral. For an
event $B$ of a probability space with $P(B)>0$ the conditional probabilities $P(A\mid B)$ ({prf:ref}`def-conditional-probability`) form a
probability measure $P(\,\cdot\mid B)$ on the same $\sigma$-algebra, and every random variable is also a random variable for this measure.

(sec-entropy-and-conditional-entropy)=
## Entropy and conditional entropy

:::{prf:definition} Shannon entropy
:label: def-shannon-entropy

Let $(\Omega,\mathcal{F},P)$ be a probability space. A random variable $X$ on $\Omega$ with values in a measurable space $S$ is *discrete*
if the sets with one element in $S$ are measurable and there is a countable set $C\subseteq S$ with $P(X\in C)=1$. Let $X$ be such a
variable.

1. The *entropy*, or *Shannon entropy*, of $X$ is

   $$
   H(X)=\sum_{x\in S}\varphi\big(P(X=x)\big)=\sum_{x\in S}P(X=x)\log\frac1{P(X=x)}\in[0,\infty] ,
   $$

   where $\varphi(0)=0$ and $\varphi(t)=-t\log t$ for $t>0$, and where the terms with $P(X=x)=0$ in the last sum are $0$.
1. Let $B$ be an event with $P(B)>0$. Then $X$ is also discrete for the probability measure $P(\,\cdot\mid B)$, and its entropy for this
   measure is $H(X\mid B)=\sum_{x\in S}\varphi(P(X=x\mid B))$.
1. If $X_1,\dots,X_n$ are discrete random variables on $\Omega$ with values in $S_1,\dots,S_n$, then $(X_1,\dots,X_n)$ is a discrete random
   variable with values in $S_1\times\dots\times S_n$. Its entropy $H(X_1,\dots,X_n)$ is the *joint entropy* of $X_1,\dots,X_n$.
1. If $Y$ is a discrete random variable on $\Omega$ with values in $T$, then the *conditional entropy* of $X$ given $Y$ is

   $$
   H(X\mid Y)=\sum_{y\in T,\ P(Y=y)>0}P(Y=y)\,H(X\mid Y=y)\in[0,\infty] .
   $$

   We write $H(X\mid Y,Z)$ for the conditional entropy of $X$ given $(Y,Z)$.
1. The *binary entropy* of a number $p\in[0,1]$ is $h_{\mathrm b}(p)=\varphi(p)+\varphi(1-p)$.
:::

In (3) the map $(X_1,\dots,X_n)$ is measurable for the product $\sigma$-algebra by {prf:ref}`prop-maps-into-products`, the sets with one
element are boxes and so measurable, and a product of countable sets $C_i$ with $P(X_i\in C_i)=1$ is countable and has the probability $1$.
The entropy depends only on the numbers $P(X=x)$, that is, on the distribution of $X$, and even only on the family of those among them that
are positive: the names of the values are irrelevant. The binary entropy of $p$ is the entropy of every variable that has two given values
with the probabilities $p$ and $1-p$. With logarithms to the base $2$ all entropies are divided by $\log2$, and the unit is called a bit.

The conditional entropy can be written as one sum. For discrete $X$ and $Y$ we have

$$
H(X\mid Y)=\sum_{(x,y),\ P(X=x,\,Y=y)>0}P(X=x,\,Y=y)\,\log\frac{P(Y=y)}{P(X=x,\,Y=y)} ,
$$ (eq-conditional-entropy-as-a-sum)

because $P(Y=y)\,\varphi(P(X=x\mid Y=y))$ is the term of the pair $(x,y)$ if $P(X=x,Y=y)>0$, and it is $0$ if $P(Y=y)>0$ and $P(X=x,Y=y)=0$.

Independence of discrete random variables $X_1,\dots,X_n$ ({prf:ref}`def-independence`) means that

$$
P(X_1=x_1,\dots,X_n=x_n)=P(X_1=x_1)\cdots P(X_n=x_n)
$$ (eq-independence-of-discrete-variables)

for all $x_1\in S_1,\dots,x_n\in S_n$, where $S_i$ is the space of the values of $X_i$. Independence gives this for the sets $A_i=\{x_i\}$.
Conversely, if this holds, and if $A_i\subseteq S_i$ is measurable for every $i$, then the sum over the points of $(A_1\cap
C_1)\times\dots\times(A_n\cap C_n)$, with countable sets $C_i$ such that $P(X_i\in C_i)=1$, gives $P(X_1\in A_1,\dots,X_n\in A_n)=P(X_1\in
A_1)\cdots P(X_n\in A_n)$. If some of the sets $A_i$ are equal to $S_i$, then this is the condition for the other variables.

(sec-gibbs-inequality)=
## Gibbs's inequality

:::{prf:theorem} Gibbs's inequality
:label: thm-gibbs-inequality

1. Let $p$ be a probability mass function on a countable set $I$, and let $q\colon I\to[0,1]$ be a function with $\sum_{i\in I}q(i)\leq1$.
   Then

   $$
   \sum_{i\in I}p(i)\log\frac1{p(i)}\leq\sum_{i\in I}p(i)\log\frac1{q(i)}
   $$

   in $[0,\infty]$, where a term with $p(i)=0$ is $0$, and a term with $p(i)>0=q(i)$ is $\infty$. If the left side is finite, then equality
   holds if and only if $p=q$.
1. Let $\mu$ be a measure on a measurable space $S$, and let $f\colon S\to[0,\infty)$ and $g\colon S\to(0,\infty)$ be measurable functions
   with $\int f\,d\mu=1$ and $\int g\,d\mu\leq1$, such that $f\log g$ is integrable. Let $\varphi(0)=0$ and $\varphi(t)=-t\log t$ for $t>0$.
   Then $\int(\varphi\circ f)^+\,d\mu$ is finite, and

   $$
   \int\varphi\circ f\,d\mu=\int(\varphi\circ f)^+\,d\mu-\int(\varphi\circ f)^-\,d\mu\leq-\int f\log g\,d\mu
   $$

   in $[-\infty,\infty)$, with equality if and only if $f=g$ almost everywhere.
:::

:::{prf:proof}
(1) Let $a_i$ and $b_i$ be the terms on the left side and on the right side. We claim that

$$
a_i+p(i)\leq b_i+q(i)\qquad(i\in I),
$$

and that equality holds if and only if $p(i)=q(i)$. If $p(i)=0$, this is $0\leq q(i)$. If $p(i)>0=q(i)$, then $b_i=\infty$ and
$a_i+p(i)<\infty$. If both numbers are positive, then

$$
a_i-b_i=p(i)\log\frac{q(i)}{p(i)}\leq p(i)\Big(\frac{q(i)}{p(i)}-1\Big)=q(i)-p(i)
$$

by $\log t\leq t-1$, with equality if and only if $q(i)=p(i)$. We sum over $i$ and get $\sum_ia_i+1\leq\sum_ib_i+\sum_iq(i)\leq\sum_ib_i+1$,
and so $\sum_ia_i\leq\sum_ib_i$. If $\sum_ia_i=\sum_ib_i$ is finite, then the sums of the two families $a_i+p(i)$ and $b_i+q(i)$ are finite
and equal, and so the families agree term by term. Hence $p=q$. The converse is clear.

(2) Let $k=g-f-f\log g$. This function is integrable, and

$$
\int k\,d\mu=\int g\,d\mu-1-\int f\log g\,d\mu\leq-\int f\log g\,d\mu .
$$

We have $\varphi\circ f\leq k$ on $S$, with equality exactly at the points where $f=g$: at a point where $f=0$ the inequality is $0\leq g$,
and here $g>0$; at a point where $f>0$ we have $\varphi(f)+f\log g=f\log(g/f)\leq g-f$, with equality if and only if $g=f$. So
$(\varphi\circ f)^+\leq k^+$ has a finite integral. If $\varphi\circ f$ is integrable, then $\int\varphi\circ f\,d\mu\leq\int
k\,d\mu\leq-\int f\log g\,d\mu$ by {prf:ref}`prop-rules-for-integrable-functions`(3), and equality implies that $\varphi\circ f=k$ almost
everywhere, that is, $f=g$ almost everywhere. If $\varphi\circ f$ is not integrable, then $\int\varphi\circ f\,d\mu=-\infty$, and the
inequality is strict. Conversely, if $f=g$ almost everywhere, then $\varphi\circ f=-f\log g$ almost everywhere, and equality holds.
:::

(sec-rules-for-the-shannon-entropy)=
## Rules for the entropy

:::{prf:proposition} Rules for the entropy
:label: prop-shannon-entropy

Let $X$, $Y$, $Z$, and $X_1,\dots,X_n$ be discrete random variables on a probability space $(\Omega,\mathcal{F},P)$.

1. We have $H(X)=0$ if and only if there is a value $x$ with $P(X=x)=1$. If $C$ is a finite set with $N$ elements and $P(X\in C)=1$, then
   $H(X)\leq\log N$, with equality if and only if $P(X=x)=\frac1N$ for all $x\in C$.
1. *Chain rule.* $H(X,Y)=H(Y)+H(X\mid Y)$ and $H(X,Y\mid Z)=H(Y\mid Z)+H(X\mid Y,Z)$.
1. *Maps.* Let $f$ be a measurable map from the space of the values of $X$ to a measurable space in which the sets with one element are
   measurable. Then $f(X)$ is discrete, and

   $$
   H(X)=H(f(X))+H(X\mid f(X)) .
   $$

   So $H(f(X))\leq H(X)$. Equality holds if $f$ is injective on a countable set $C$ with $P(X\in C)=1$.
1. *Conditioning.* $H(X\mid Y)\leq H(X)$ and $H(X\mid Y,Z)\leq H(X\mid Z)$. If $X$ and $Y$ are independent, then $H(X\mid Y)=H(X)$. If
   $H(X\mid Y)=H(X)<\infty$, then $X$ and $Y$ are independent.
1. *Subadditivity.* $H(X_1,\dots,X_n)\leq H(X_1)+\dots+H(X_n)$ and $H(X_1,\dots,X_n\mid Z)\leq H(X_1\mid Z)+\dots+H(X_n\mid Z)$. In the
   first inequality equality holds if $X_1,\dots,X_n$ are independent, and only then if the right side is finite.
1. *Binary entropy.* $h_{\mathrm b}(p)\leq\log2$ for every $p\in[0,1]$, with equality only for $p=\frac12$, and

   $$
   p\log\frac1p\leq h_{\mathrm b}(p)\leq p\Big(1+\log\frac1p\Big)\qquad(0<p\leq1) .
   $$
:::

:::{prf:proof}
(1) The terms $\varphi(P(X=x))$ are nonnegative, and they are $0$ only if $P(X=x)$ is $0$ or $1$. Since the numbers $P(X=x)$ have the sum
$1$, all terms vanish if and only if one of the numbers is $1$. For the second claim we apply {prf:ref}`thm-gibbs-inequality`(1) to
$p(x)=P(X=x)$ and $q(x)=\frac1N$ on $C$. The left side is $H(X)$, a finite sum, and the right side is $\log N$.

(2) Let $p(x,y)=P(X=x,Y=y)$ and $p(y)=P(Y=y)$. If $p(x,y)>0$, then

$$
\log\frac1{p(x,y)}=\log\frac1{p(y)}+\log\frac{p(y)}{p(x,y)} ,
$$

and both terms on the right are nonnegative, since $p(x,y)\leq p(y)\leq1$. We multiply by $p(x,y)$ and sum over the pairs with $p(x,y)>0$.
The left side gives $H(X,Y)$. The first term on the right gives $H(Y)$, because $\sum_xp(x,y)=p(y)$, and the second term gives $H(X\mid Y)$
by {eq}`eq-conditional-entropy-as-a-sum`. This is the first formula. For the second one let $z$ be a value with $P(Z=z)>0$. For the
probability measure $P(\,\cdot\mid Z=z)$ the first formula says that

$$
H(X,Y\mid Z=z)=H(Y\mid Z=z)+\sum_yP(Y=y\mid Z=z)\,H(X\mid Y=y,Z=z) ,
$$

where $y$ runs through the values with $P(Y=y,Z=z)>0$, since conditioning the measure $P(\,\cdot\mid Z=z)$ on $Y=y$ gives $P(\,\cdot\mid
Y=y,Z=z)$. We multiply by $P(Z=z)$ and sum over $z$. As $P(Z=z)P(Y=y\mid Z=z)=P(Y=y,Z=z)$, the last terms add up to $H(X\mid Y,Z)$.

(3) If $C$ is countable and $P(X\in C)=1$, then $f(C)$ is countable and $P(f(X)\in f(C))=1$. So $f(X)$ is discrete. We have
$P(X=x,f(X)=t)=P(X=x)$ if $t=f(x)$, and this probability is $0$ otherwise. So $H(X,f(X))=H(X)$, and the formula is the chain rule for the
pair $(X,f(X))$. Let $f$ be injective on $C$, and let $t$ be a value with $P(f(X)=t)>0$. Then $t=f(x)$ for exactly one $x\in C$, and
$P(X=x\mid f(X)=t)=1$. So $H(X\mid f(X)=t)=0$ by (1), and $H(X\mid f(X))=0$.

(4) Let $C$ be a countable set with $P(X\in C)=1$, and let $y$ be a value with $P(Y=y)>0$. By {prf:ref}`thm-gibbs-inequality`(1), for
$x\mapsto P(X=x\mid Y=y)$ and $x\mapsto P(X=x)$ on $C$,

$$
H(X\mid Y=y)\leq\sum_{x\in C}P(X=x\mid Y=y)\log\frac1{P(X=x)} .
$$

We multiply by $P(Y=y)$ and sum over $y$. Since $\sum_yP(X=x,Y=y)=P(X=x)$, the right side becomes $H(X)$. This is the first inequality. If
$H(X\mid Y)=H(X)<\infty$, then the inequalities for the single values $y$ are equalities of finite numbers. So $P(X=x\mid Y=y)=P(X=x)$ for
all $x\in C$ and all $y$ with $P(Y=y)>0$, again by {prf:ref}`thm-gibbs-inequality`(1). Hence $P(X=x,Y=y)=P(X=x)P(Y=y)$ for all $x$ and $y$,
because both sides are $0$ if $x\notin C$ or $P(Y=y)=0$, and $X$ and $Y$ are independent by {eq}`eq-independence-of-discrete-variables`.
Conversely, if $X$ and $Y$ are independent, then $P(X=x\mid Y=y)=P(X=x)$, so $H(X\mid Y=y)=H(X)$ for all $y$ with $P(Y=y)>0$, and $H(X\mid
Y)=H(X)$. For the second inequality we apply the first one to the probability measures $P(\,\cdot\mid Z=z)$ with $P(Z=z)>0$, multiply by
$P(Z=z)$, and sum over $z$, as in the proof of (2).

(5) For $n=1$ there is nothing to prove. Let $n\geq2$, and let $X'=(X_1,\dots,X_{n-1})$. By (2) and (4)

$$
H(X_1,\dots,X_n)=H(X')+H(X_n\mid X')\leq H(X')+H(X_n) ,
$$

and the first inequality follows by induction. If the variables are independent, then $X_n$ and $X'$ are independent by
{prf:ref}`prop-independent-blocks`(1), and equality holds by (4) and by induction. Now let the right side be finite, and let equality hold.
Then $H(X')=H(X_1)+\dots+H(X_{n-1})$ and $H(X_n\mid X')=H(X_n)<\infty$, since no term is larger than its bound. By induction
$X_1,\dots,X_{n-1}$ are independent, and by (4) $X_n$ and $X'$ are independent. So {eq}`eq-independence-of-discrete-variables` holds for
$X_1,\dots,X_n$. The inequality for the conditional entropies follows from the first one for the probability measures $P(\,\cdot\mid Z=z)$,
as before.

(6) The number $h_{\mathrm b}(p)$ is the entropy of a random variable with the values $1$ and $0$ and with the probabilities $p$ and $1-p$.
So the first claim follows from (1) with $N=2$. The lower bound holds since $\varphi(1-p)\geq0$. For $p<1$ the inequality $\log t\leq t-1$
with $t=\frac1{1-p}$ gives $-\log(1-p)\leq\frac p{1-p}$, and so $\varphi(1-p)\leq p$. This holds for $p=1$ as well, and the upper bound
follows.
:::

In particular, if a discrete variable $Y$ is a measurable function of $(X_1,\dots,X_n)$, then $H(Y)\leq H(X_1)+\dots+H(X_n)$ by items (3)
and (5). So one can bound the entropy of $Y$ by finding variables of small entropy that determine $Y$ together.

:::{prf:example} Entropies
:label: ex-shannon-entropy

1. Let $X_1,\dots,X_n$ be independent random variables, each of which has two values with the probability $\frac12$ each. Then
   $H(X_1,\dots,X_n)=n\log2$. A random variable $X$ with $P(X=1)=\frac12$, $P(X=2)=\frac14$, and $P(X=3)=P(X=4)=\frac18$ has the entropy
   $\frac74\log2$, which is less than the largest possible value $\log4=2\log2$ for four values.
1. The entropy can be infinite. Let $c>0$ be the number with $\sum_{k\geq2}\frac c{k(\log k)^2}=1$, and let $X$ be a random variable with
   $P(X=k)=\frac c{k(\log k)^2}$ for the integers $k\geq2$. Then $H(X)=\infty$.
1. In {prf:ref}`prop-shannon-entropy`(4) the hypothesis that $H(X)$ is finite is needed. Let $U$ and $V$ be independent discrete random
   variables such that $H(V)=\infty$ and $U$ is not almost surely constant. Let $X=(U,V)$ and $Y=U$. Then $H(X\mid Y)=H(X)=\infty$, but $X$
   and $Y$ are not independent.
:::

:::{prf:proof}
(1) The first claim follows from {prf:ref}`prop-shannon-entropy`(1) and (5). In the second one the sum is
$\frac12\log2+\frac14\log4+\frac28\log8=\big(\frac12+\frac12+\frac34\big)\log2$.

(2) The numbers $\frac1{k(\log k)^2}$ and $\frac1{k\log k}$ decrease for $k\geq2$. By {prf:ref}`lem-cauchy-condensation` the first family is
summable, since the numbers $2^j\frac1{2^j(j\log2)^2}=\frac1{(\log2)^2j^2}$ with $j\geq1$ are summable by {prf:ref}`thm-p-series`, and the
second family is not summable, since the numbers $2^j\frac1{2^jj\log2}=\frac1{j\log2}$ are not summable by {prf:ref}`thm-harmonic-series`.
(In the lemma we give the family at $0$ and $1$ the value that it has at $2$, which changes one term of the condensed family.) For all
sufficiently large $k$ we have $\log\frac1{P(X=k)}=\log k+2\log\log k-\log c\geq\frac12\log k$, and so $\varphi(P(X=k))\geq\frac
c2\cdot\frac1{k\log k}$. Hence $H(X)=\infty$.

(3) We have $H(X)\geq H(V)=\infty$ by {prf:ref}`prop-shannon-entropy`(3). If $P(U=u)>0$, then $P(X=(u,v)\mid U=u)=P(V=v)$ by independence,
so $H(X\mid U=u)=H(V)=\infty$, and therefore $H(X\mid Y)=\infty$. There is a value $u$ with $0<P(U=u)<1$. The events $\{X\in\{u\}\times
S\}$, where $S$ is the space of the values of $V$, and $\{Y=u\}$ are both equal to $\{U=u\}$, and $P(U=u)\neq P(U=u)^2$. So $X$ and $Y$ are
not independent.
:::

Variables $U$ and $V$ as in (3) exist by {prf:ref}`thm-independent-variables-and-products`(2) and by (2).

:::{prf:proposition} Sums with random signs
:label: prop-entropy-of-random-signed-sums

Let $x_1,\dots,x_n$ be vectors of a real vector space $V$ that span a subspace of dimension $r$. Let $\varepsilon_1,\dots,\varepsilon_n$ be
independent random variables with values in $\{1,-1\}$ and with $P(\varepsilon_k=1)=P(\varepsilon_k=-1)=\frac12$ for every $k$, and let
$Z=\varepsilon_1x_1+\dots+\varepsilon_nx_n$, a random variable with values in $V$ with the $\sigma$-algebra of all subsets. Let
$J\subseteq\{1,\dots,n\}$ be a set such that the family $(x_k)_{k\in J}$ is a basis of the subspace, and let $W=(\varepsilon_k)_{k\notin
J}$. Then $H(Z\mid W)=r\log2$, and

$$
r\log2\leq H(Z)\leq n\log2 .
$$
:::

:::{prf:proof}
The set $J$ has $r$ elements. Let $w=(w_k)_{k\notin J}$ be a family of $n-r$ signs. Then $P(W=w)=2^{-(n-r)}$, and by independence each of
the $2^r$ families $(\varepsilon_k)_{k\in J}$ of signs has the conditional probability $2^{-r}$ given $W=w$. If $W=w$, then $Z=\sum_{k\in
J}\varepsilon_kx_k+\sum_{k\notin J}w_kx_k$. The vectors $x_k$ with $k\in J$ are linearly independent, so that different families of signs
give different values of $Z$. So $Z$ has, given $W=w$, exactly $2^r$ values, each with the conditional probability $2^{-r}$, and $H(Z\mid
W=w)=r\log2$. The mean value over $w$ is $H(Z\mid W)=r\log2$, and $H(Z\mid W)\leq H(Z)$ by {prf:ref}`prop-shannon-entropy`(4). Finally, $Z$
is a function of $(\varepsilon_1,\dots,\varepsilon_n)$, and so $H(Z)\leq H(\varepsilon_1,\dots,\varepsilon_n)\leq n\log2$ by items (3), (5),
and (1) of {prf:ref}`prop-shannon-entropy`.
:::

The next lemma concerns the information that is given by a variable if its value is revealed only when it lies in a set $B$.

:::{prf:lemma} A variable of which only some values are revealed
:label: lem-entropy-of-a-restricted-value

Let $X$ be a discrete random variable with values in $S$, let $B\subseteq S$ be a measurable set, and let $*$ be a point that is not in $S$.
Let $X_B$ be the random variable that is equal to $X$ if $X\in B$, and equal to $*$ if $X\notin B$. Let $p=P(X\in B)$. If $p>0$, then

$$
H(X_B)=h_{\mathrm b}(p)+p\,H(X\mid X\in B) ,
$$

and if $p=0$, then $H(X_B)=0$.
:::

:::{prf:proof}
The values of $X_B$ lie in $S\cup\{*\}$, where a set is measurable if its intersection with $S$ is measurable in $S$. So $X_B$ is
measurable, and it is discrete. If $p=0$, then $X_B=*$ almost surely, and $H(X_B)=0$ by {prf:ref}`prop-shannon-entropy`(1). Let $p>0$, and
let $Y=1$ if $X\in B$ and $Y=0$ otherwise. Then $Y$ is a function of $X_B$, and so $H(X_B)=H(Y)+H(X_B\mid Y)$ by
{prf:ref}`prop-shannon-entropy`(3). Here $H(Y)=h_{\mathrm b}(p)$. Given $Y=1$, the variables $X_B$ and $X$ are equal, and so $H(X_B\mid
Y=1)=H(X\mid X\in B)$. If $p<1$, then given $Y=0$ the variable $X_B$ is constant, and $H(X_B\mid Y=0)=0$. So $H(X_B\mid Y)=p\,H(X\mid X\in
B)$.
:::

(sec-differential-entropy)=
## Differential entropy

:::{prf:definition} Differential entropy
:label: def-differential-entropy

Let $d\geq1$, and let $X$ be a random variable with values in $\mathbb{R}^d$ that has a density $f\colon\mathbb{R}^d\to[0,\infty)$ with
respect to Lebesgue measure, and let $\varphi(0)=0$ and $\varphi(t)=-t\log t$ for $t>0$. If the positive or the negative part of the
function $\varphi\circ f$ has a finite integral, then the *differential entropy* of $X$ is

$$
h(X)=\int_{\mathbb{R}^d}\varphi(f(x))\,dx=-\int_{\{f>0\}}f(x)\log f(x)\,dx\in[-\infty,\infty] ,
$$

that is, the integral of the positive part minus the integral of the negative part.
:::

Two densities of $X$ are equal almost everywhere ({prf:ref}`thm-uniqueness-of-densities`), so $h(X)$ does not depend on the choice of $f$. A
density has finite values almost everywhere, and so the condition that all its values are finite is no restriction. The differential entropy
can be negative: if $X$ is uniformly distributed on an interval of length $a>0$, then $h(X)=\log a$. In particular it depends on the unit of
length, in contrast to the entropy of a discrete variable, for which the names of the values are irrelevant.

:::{prf:lemma} Normal distributions have the largest differential entropy
:label: lem-gaussian-maximal-entropy

Let $d\geq1$, and let $X=(X_1,\dots,X_d)$ be a random variable with values in $\mathbb{R}^d$ that has a density with respect to Lebesgue
measure. Suppose that $X_1,\dots,X_d$ are square integrable, and let $m=(\mathbb{E}(X_1),\dots,\mathbb{E}(X_d))$ and
$K=(\operatorname{Cov}(X_i,X_j))_{i,j}$. Then $\det K>0$, the differential entropy of $X$ is defined, and

$$
h(X)\leq\frac12\log\big((2\pi e)^d\det K\big) ,
$$

with equality if and only if $X$ has the normal distribution $N(m,K)$. In particular, for $d=1$ we have

$$
h(X)\leq\frac12\log\big(2\pi e\operatorname{Var}(X)\big) ,
$$

with equality if and only if $X$ has the normal distribution $N(\mathbb{E}(X),\operatorname{Var}(X))$.
:::

:::{prf:proof}
For $t\in\mathbb{R}^d$ we have $t\cdot Kt=\operatorname{Var}(t\cdot X)\geq0$ by {prf:ref}`thm-variance-of-sums`(1). Suppose that $t\cdot
Kt=0$ for some $t\neq0$. Then $t\cdot X=t\cdot m$ almost surely, by {prf:ref}`prop-rules-for-variance`(3), so that $X$ lies almost surely in
a hyperplane. This is a null set for Lebesgue measure ({prf:ref}`prop-null-sets-in-euclidean-space`(2)), and so it has the probability $0$,
because $X$ has a density. This is a contradiction. So $t\cdot Kt>0$ for all $t\neq0$, all eigenvalues of the symmetric matrix $K$ are
positive, and $\det K>0$ by {prf:ref}`thm-finite-dimensional-spectral-theorem`.

Let $f$ be a density of $X$ with finite values, and let $g$ be the density of $N(m,K)$ in
{prf:ref}`thm-multivariate-normal-distributions`(3). Then $g>0$, $\int g(x)\,dx=1$, and

$$
\log g(x)=-\frac12\log\big((2\pi)^d\det K\big)-\frac12(x-m)\cdot K^{-1}(x-m)
$$

is a polynomial of degree at most $2$ in the coordinates of $x$. Since the $X_i$ are square integrable, $\log g(X)$ is integrable. So $f\log
g$ is integrable, and $\int f\log g\,dx=\mathbb{E}(\log g(X))$ by {prf:ref}`prop-expectation-from-distribution`(2). Moreover

$$
\mathbb{E}\big((X-m)\cdot K^{-1}(X-m)\big)=\sum_{i,j}(K^{-1})_{ij}\operatorname{Cov}(X_i,X_j)=\operatorname{tr}(K^{-1}K)=d ,
$$

because $K$ is symmetric. Hence

$$
-\int f\log g\,dx=\frac12\log\big((2\pi)^d\det K\big)+\frac d2=\frac12\log\big((2\pi e)^d\det K\big) .
$$

By {prf:ref}`thm-gibbs-inequality`(2) the integral of $(\varphi\circ f)^+$ is finite, so $h(X)$ is defined, and it is at most this number,
with equality if and only if $f=g$ almost everywhere. This means that $X$ has the distribution $N(m,K)$, by
{prf:ref}`prop-rules-for-densities`(1) and {prf:ref}`thm-uniqueness-of-densities`. For $d=1$ we have $K=(\operatorname{Var}(X))$, and $g$ is
the density of $N(\mathbb{E}(X),\operatorname{Var}(X))$ in {prf:ref}`def-normal-distribution`.
:::

(sec-entropy-of-integer-valued-variables)=
## Integer-valued variables

A random variable is integer-valued if its values lie in $\mathbb{Z}$, with the $\sigma$-algebra of all subsets. It is discrete, and it is
also a real random variable. The differential entropy bounds the entropy of such a variable, by the following observation.

:::{prf:lemma} Uniform noise
:label: lem-integer-variable-with-uniform-noise

Let $X$ be an integer-valued random variable, and let $U$ be a random variable that is uniformly distributed on $[0,1)$ and independent of
$X$. Then $X+U$ has the density $f(t)=P(X=\lfloor t\rfloor)$ with respect to Lebesgue measure, and

$$
h(X+U)=H(X) .
$$

If $X$ is square integrable, then $X+U$ is square integrable, and $\operatorname{Var}(X+U)=\operatorname{Var}(X)+\frac1{12}$.
:::

:::{prf:proof}
Let $\lambda$ be Lebesgue measure, and let $A\subseteq\mathbb{R}$ be a Borel set. Since $\lambda$ is invariant under translations
({prf:ref}`thm-lebesgue-measure-on-euclidean-space`(2)),

$$
\begin{aligned}
P(X+U\in A)&=\sum_{k\in\mathbb{Z}}P(X=k)\,P(k+U\in A)\\
&=\sum_{k\in\mathbb{Z}}P(X=k)\,\lambda\big(A\cap[k,k+1)\big)=\int_Af\,d\lambda ,
\end{aligned}
$$

where the last step holds because $f$ has the value $P(X=k)$ on $[k,k+1)$ ({prf:ref}`prop-integral-of-nonnegative-functions`(5)). So $f$ is
a density of $X+U$. The function $\varphi\circ f$ is nonnegative, since $0\leq f\leq1$, and it has the value $\varphi(P(X=k))$ on $[k,k+1)$.
So its integral is $\sum_k\varphi(P(X=k))=H(X)$. If $X$ is square integrable, then so is $X+U$, as $U$ is bounded, and the variance of the
sum of the independent variables is the sum of the variances ({prf:ref}`thm-variance-of-sums`(2)), where $\operatorname{Var}(U)=\frac1{12}$
by {prf:ref}`ex-uniform-distributions`(2), since $U$ is also uniformly distributed on $[0,1]$.
:::

:::{prf:proposition} Entropy of an integer-valued variable
:label: prop-entropy-of-an-integer-variable

Let $X$ be an integer-valued random variable.

1. If $X$ is square integrable, then

   $$
   H(X)<\frac12\log\Big(2\pi e\Big(\operatorname{Var}(X)+\frac1{12}\Big)\Big) .
   $$
1. Let $F\colon[0,\infty)\to[0,\infty)$ be the function

   $$
   F(u)=\begin{cases}0&\text{if }u=0,\\u(1+|\log u|)&\text{if }0<u\leq1,\\1+\log u&\text{if }u>1.\end{cases}
   $$

   It is continuous and nondecreasing. If $u\geq0$ is a real number with $\mathbb{E}(X^2)\leq u$, then

   $$
   H(X)\leq\frac52\,F(u) .
   $$
:::

:::{prf:proof}
(1) The entropy and the variance of $X$ depend only on the distribution of $X$ ({prf:ref}`prop-expectation-from-distribution`(3)). So by
{prf:ref}`thm-independent-variables-and-products`(2) we may assume that there is a random variable $U$ on the same probability space that is
uniformly distributed on $[0,1)$ and independent of $X$. By {prf:ref}`lem-integer-variable-with-uniform-noise` and
{prf:ref}`lem-gaussian-maximal-entropy`

$$
H(X)=h(X+U)\leq\frac12\log\Big(2\pi e\Big(\operatorname{Var}(X)+\frac1{12}\Big)\Big) ,
$$

with equality only if $X+U$ has a normal distribution $N(m,v)$ with $v>0$. In this case the density $f$ of
{prf:ref}`lem-integer-variable-with-uniform-noise` is equal almost everywhere to the density $g$ of $N(m,v)$
({prf:ref}`thm-uniqueness-of-densities`). But $f$ is constant on $(0,1)$. So the continuous function $g$ is constant on $(0,1)$, and then
$(t-m)^2$ is constant for $0<t<1$, which is false. Hence the inequality is strict.

(2) *The function $F$.* For $0<u\leq1$ we have $F(u)=u(1-\log u)=u+\varphi(u)$, which tends to $0$ as $u\to0$, and which has the derivative
$-\log u\geq0$. For $u\geq1$ the function $1+\log u$ increases, and both formulas give $F(1)=1$. So $F$ is continuous, and it is
nondecreasing by {prf:ref}`thm-derivative-monotone`.

*The case $u=0$.* Here $X=0$ almost surely by {prf:ref}`prop-markov-inequality`, and $H(X)=0$.

*The case $u>1$.* We have $\operatorname{Var}(X)\leq\mathbb{E}(X^2)\leq u$ by {prf:ref}`prop-rules-for-variance`(1), and
$u+\frac1{12}\leq\frac{13}{12}u$. Since $\pi<3.15$ and $2.7<e<2.72$, we also have

$$
2\pi e\cdot\frac{13}{12}<19<e^3 .
$$ (eq-entropy-numerical-bound)

So (1) gives $H(X)<\frac12\log(e^3u)=\frac32+\frac12\log u\leq\frac52(1+\log u)$.

*The case $0<u\leq1$.* Let $p=P(X\neq0)$. Since $X^2\geq1$ where $X\neq0$, we have $p\leq\mathbb{E}(X^2)\leq u$. If $p=0$, then $H(X)=0$.
Let $p>0$, and let $B=\mathbb{Z}\setminus\{0\}$. The variable $X_B$ of {prf:ref}`lem-entropy-of-a-restricted-value` arises from $X$ if the
value $0$ is renamed $*$. So by {prf:ref}`prop-shannon-entropy`(3) and the lemma

$$
H(X)=H(X_B)=h_{\mathrm b}(p)+p\,H(X\mid X\in B) .
$$

The probability measure $P(\,\cdot\mid X\in B)$ has the density $\frac1p1_{\{X\in B\}}$ with respect to $P$, and so the second moment of $X$
for this measure is $\frac1p\mathbb{E}(X^21_{\{X\in B\}})\leq\frac up$, by {prf:ref}`thm-integration-with-density`(1). Its variance for this
measure is not larger. Since $\frac up\geq1$, we have $\frac up+\frac1{12}\leq\frac{13}{12}\cdot\frac up$. So (1), applied to the measure
$P(\,\cdot\mid X\in B)$, and {eq}`eq-entropy-numerical-bound` and the inequality $\log t\leq t-1$ give

$$
H(X\mid X\in B)<\frac12\log\Big(e^3\,\frac up\Big)=\frac32+\frac12\log\frac up\leq1+\frac u{2p} .
$$

Hence $p\,H(X\mid X\in B)\leq p+\frac u2\leq\frac32u$. By {prf:ref}`prop-shannon-entropy`(6) and because $F$ is nondecreasing, $h_{\mathrm
b}(p)\leq p(1+\log\frac1p)=F(p)\leq F(u)$. As $u\leq F(u)$, we get $H(X)\leq F(u)+\frac32u\leq\frac52F(u)$.
:::

The bound in (1) does not tend to $0$ if the variance tends to $0$, since $\frac12\log\frac{2\pi e}{12}>0$. For variables with a small
second moment the bound in (2) is better. A similar bound holds for the part of a variable that consists of its exceptional values.

:::{prf:proposition} Entropy of the exceptional values
:label: prop-entropy-of-exceptional-values

Let $X$ be an integer-valued random variable, and let $u>0$ be a real number with $\mathbb{E}(X^2)\leq u$. Let $B\subseteq\mathbb{Z}$, and
let $0<q\leq1$ be a number with $P(X\in B)\leq q$. Let $X_B$ be the variable of {prf:ref}`lem-entropy-of-a-restricted-value`, which is equal
to $X$ if $X\in B$, and equal to a point $*\notin\mathbb{Z}$ otherwise. Then

$$
H(X_B)\leq q\Big(1+\log\frac1q\Big)+\frac q2\log\Big(2\pi e\Big(\frac uq+\frac1{12}\Big)\Big) .
$$
:::

:::{prf:proof}
Let $p=P(X\in B)$, let $a=2\pi eu$, and let $b=\frac{2\pi e}{12}=\frac{\pi e}6$. Then $a>0$, and $b>1$ because $\pi>3$ and $e>2$. If $p=0$,
then $H(X_B)=0$ by {prf:ref}`lem-entropy-of-a-restricted-value`, and the right side is positive. Let $p>0$. As in the proof of
{prf:ref}`prop-entropy-of-an-integer-variable`(2), the second moment of $X$ for the measure $P(\,\cdot\mid X\in B)$ is at most $\frac up$,
and so is the variance. So {prf:ref}`prop-entropy-of-an-integer-variable`(1) for this measure gives $H(X\mid X\in B)\leq\frac12\log(\frac
ap+b)$. With {prf:ref}`lem-entropy-of-a-restricted-value` and {prf:ref}`prop-shannon-entropy`(6) we get

$$
H(X_B)\leq p\Big(1+\log\frac1p\Big)+\frac12\psi(p),\qquad\psi(s)=s\log\Big(\frac as+b\Big)\quad(0<s\leq1) .
$$

It remains to see that the right side does not decrease if $p$ is replaced by $q\geq p$ ({prf:ref}`thm-derivative-monotone`). The function
$s(1+\log\frac1s)$ has the derivative $\log\frac1s\geq0$. With $w=\frac as+b$ we have

$$
\psi'(s)=\log w-\frac{a/s}w=\log w-1+\frac bw .
$$

The inequality $\log t\leq t-1$ for $t=\frac1w$ says that $\log w\geq1-\frac1w$. So $\psi'(s)\geq\frac{b-1}w>0$.
:::

For a fixed $u$ the bound tends to $0$ as $q\to0$. The variable $X$ is determined by $X_B$ and $X_{\mathbb{Z}\setminus B}$ together. So if
the values in $B$ are improbable, then one can reveal them at a small cost, and the remaining uncertainty concerns a variable with values in
$\mathbb{Z}\setminus B$ and one further value.

:::{prf:example} How sharp the bounds are
:label: ex-entropy-of-integer-variables

1. Let $X$ be uniformly distributed on $\{1,\dots,N\}$ with $N\geq1$. Then $H(X)=\log N$, and the bound in
   {prf:ref}`prop-entropy-of-an-integer-variable`(1) is $\log N+\frac12\log\frac{\pi e}6$. The difference does not depend on $N$, and it is
   less than $0.18$. Moreover $H(X)\geq\frac12\log\mathbb{E}(X^2)$, so that the order of the bound in
   {prf:ref}`prop-entropy-of-an-integer-variable`(2) for large $u$ is right up to a constant factor.
1. Let $0<u\leq1$, and let $P(X=1)=u$ and $P(X=0)=1-u$. Then $\mathbb{E}(X^2)=u$, and $u\log\frac1u\leq H(X)\leq u(1+\log\frac1u)$. For
   $u\leq\frac1e$ the lower bound is at least $\frac12u(1+\log\frac1u)$. So for small $u$ the bound in
   {prf:ref}`prop-entropy-of-an-integer-variable`(2) has the right order as well.
:::

:::{prf:proof}
(1) The entropy is given by {prf:ref}`prop-shannon-entropy`(1). We have $\mathbb{E}(X)=\frac{N+1}2$ and
$\mathbb{E}(X^2)=\frac{(N+1)(2N+1)}6$. So $\operatorname{Var}(X)=\frac{N^2-1}{12}$, and the bound is $\frac12\log\big(2\pi
e\frac{N^2}{12}\big)=\log N+\frac12\log\frac{\pi e}6$. The number $\frac{\pi e}6$ is less than $1.43$, and
$e^{0.36}>1+0.36+\frac{0.36^2}2+\frac{0.36^3}6>1.43$, so that $\frac12\log\frac{\pi e}6<0.18$. Finally $\mathbb{E}(X^2)\leq N^2$, since
every value is at most $N$.

(2) This is {prf:ref}`prop-shannon-entropy`(6), as $H(X)=h_{\mathrm b}(u)$. If $u\leq\frac1e$, then $\log\frac1u\geq1$.
:::

% history

In 1948 Shannon introduced the entropy of finitely many probabilities as a measure of choice and uncertainty, and remarked that the
expression is known as the entropy in statistical mechanics (Section 6, pp. 392–394 of {cite}`Shannon1948`). He asked of such a measure that
it be continuous, that it grow with the number of the cases if these are equally probable, and that it obey a rule for a choice that is made
in two steps, and stated that only the entropy has these properties, up to a constant factor (pp. 392–393 of {cite}`Shannon1948`). The same
section contains the entropy of two probabilities $p$ and $1-p$ as a function of $p$, the largest value for equal probabilities,
subadditivity with the case of equality, the definition of the conditional entropy as a mean value, and the formula that is called the chain
rule here (pp. 394–396 of {cite}`Shannon1948`). The second part of the article, printed later in the same year, defines the entropy of a
continuous distribution, derives from the calculus of variations that a normal distribution has the largest entropy for given second
moments, and points out that this entropy can be negative and depends on the coordinates (Section 20, pp. 628–631 of
{cite}`Shannon1948PartII`).

The bound of {prf:ref}`prop-entropy-of-an-integer-variable`(1) for integer-valued variables was found several times. Rioul writes that
Massey proved it in the mid-1970s in a work that was published only in the late 1980s {cite:p}`Massey1988`, that Massey's method was to add
an independent uniformly distributed variable, and that a collection of solutions to a textbook also credits an unpublished work by Willems
(Section I of the arXiv version of {cite}`Rioul2022`). According to Tamir the bound had already been published by Dyachkov, in connection
with the weighing of coins {cite:p}`Dyachkov1977`, in a contribution to a colloquium of 1975 (Section 3.2 of {cite}`Tamir2022`). Rioul's
article extends the method to Rényi entropies, proves the equality of the two entropies in
{prf:ref}`lem-integer-variable-with-uniform-noise` in this generality, and improves the bound for large variances {cite:p}`Rioul2022`. It
calls the comparison of a differential entropy with the logarithm of another density Gibbs's inequality.

The textbook of Polyanskiy and Wu treats entropy for random variables with countably many values, including variables of infinite entropy,
and derives the comparison of two distributions from the information inequality, which says that the relative entropy, or Kullback–Leibler
divergence, of two probability measures is nonnegative (Section 1.1, pp. 8–12, and Section 2.2, p. 24 of {cite}`PolyanskiyWu2024`).

Three results of this page come from a preprint by Lupini on Sidon sets, which has not been refereed: the bound of the entropy by the second
moment in {prf:ref}`prop-entropy-of-an-integer-variable`(2), the bound for the exceptional values in
{prf:ref}`prop-entropy-of-exceptional-values`, and the lower bound for sums with random signs in
{prf:ref}`prop-entropy-of-random-signed-sums`. They occur there as steps of proofs, the first of them with an unspecified constant, and they
serve to bound the entropy of sums of integer vectors with random signs and random multiplicities (proofs of Corollary 7.4, Proposition 7.5,
and Theorem 7.7 of {cite}`LupiniSidon2026`).

% formalisation-note

The formalisation links on this page point to two libraries. In Mathlib, the files `Mathlib/Analysis/SpecialFunctions/BinaryEntropy.lean`
and `Mathlib/Analysis/SpecialFunctions/Log/NegMulLog.lean` treat the binary entropy and the function $\varphi$, and
`Mathlib/InformationTheory/KullbackLeibler/Basic.lean` contains the relative entropy of two measures, with the theorems that the integral
which defines it is nonnegative and that it vanishes only for equal finite measures. In Tau Ceti, the folder
`TauCeti/InformationTheory/PartitionEntropy` and the file `TauCeti/InformationTheory/PartitionEntropy.lean` define the entropy and the
conditional entropy of maps into a countable set, with values in $[0,\infty]$, and prove the chain rule, the bound by the logarithm of the
number of values, the behaviour under maps, and subadditivity. The folder `TauCeti/InformationTheory/ConditionalLabelEntropy` contains the
chain rule for conditional entropies, and the file `TauCeti/InformationTheory/DifferentialEntropy/Basic.lean` defines the differential
entropy. The theorem on normal distributions, the bounds for integer-valued variables, and the results on revealed values and on random
signs were not found in either library.
