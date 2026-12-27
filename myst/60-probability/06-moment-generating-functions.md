---
description: "Moment generating functions determine distributions and moments, and with Markov's inequality they give exponentially small bounds for the probability of large values."
---

(sec-moment-generating-functions)=
# Moment generating functions and exponential inequalities

The moment generating function of a real random variable $X$ is the function $t\mapsto\mathbb{E}(e^{tX})$. If it is finite near $0$, then
it is analytic there, its derivatives at $0$ are the moments of $X$, and it determines the distribution of $X$. It turns sums of
independent variables into products. With Markov's inequality it gives bounds for the probability of large values that decrease
exponentially, where Chebyshev's inequality only gives a power.

This page contains, as its main results, the theorem that the moment generating function extends to a holomorphic function on a strip
({prf:ref}`thm-holomorphic-moment-generating-function`), the uniqueness theorem
({prf:ref}`thm-uniqueness-moment-generating-functions`), and Hoeffding's inequality for sums of bounded independent random variables
({prf:ref}`thm-hoeffding-inequality`).

It also contains the definition and first rules ({prf:ref}`def-moment-generating-function` and
{prf:ref}`prop-rules-for-moment-generating-functions`); the general exponential bound ({prf:ref}`prop-chernoff-bound`);
exponentially tilted measures, which express the derivatives of the logarithm of the moment generating function as an expectation and a
variance ({prf:ref}`def-tilted-measure` and {prf:ref}`prop-cumulants-and-tilted-measures`); Hoeffding's lemma
({prf:ref}`lem-hoeffding-lemma`); and sub-Gaussian random variables ({prf:ref}`def-sub-gaussian` and
{prf:ref}`prop-rules-for-sub-gaussian-variables`).

**Conventions.** On this page $(\Omega,\mathcal{F},P)$ is a probability space, and all random variables are real and defined on
it, if nothing else is said. The interior of a set $I\subseteq\mathbb{R}$ is taken in $\mathbb{R}$.

(sec-mgf-definition)=
## Moment generating functions

:::{prf:definition} Moment generating function
:label: def-moment-generating-function

Let $X$ be a real random variable, and let $I_X$ be the set of the real numbers $t$ for which $e^{tX}$ is integrable. The *moment
generating function* of $X$ is the function

$$
M_X(t)=\mathbb{E}(e^{tX})\qquad(t\in I_X),
$$

and the *cumulant generating function* of $X$ is $K_X(t)=\log M_X(t)$ for $t\in I_X$.
:::

The number $M_X(t)$ is positive, so $K_X$ is defined. The set $I_X$ contains $0$, and $M_X(0)=1$. Both functions depend only on the
distribution of $X$.

:::{prf:proposition} Rules for moment generating functions
:label: prop-rules-for-moment-generating-functions

Let $X$ and $Y$ be real random variables.

1. The set $I_X$ is an interval, and $K_X$ is convex on it.
1. If $t$ is in the interior of $I_X$, then $|X|^ne^{tX}$ is integrable for every integer $n\geq0$. So $X$ has moments of all orders if
   $0$ is in the interior of $I_X$.
1. If $a$ and $b$ are real numbers and $at\in I_X$, then $t\in I_{aX+b}$ and $M_{aX+b}(t)=e^{bt}M_X(at)$.
1. If $X$ and $Y$ are independent and $t\in I_X\cap I_Y$, then $t\in I_{X+Y}$, $M_{X+Y}(t)=M_X(t)M_Y(t)$, and
   $K_{X+Y}(t)=K_X(t)+K_Y(t)$.
:::

:::{prf:proof}
(1) Let $s,t\in I_X$ and $0<\lambda<1$. Hölder's inequality with the exponents $\frac1\lambda$ and $\frac1{1-\lambda}$ gives

$$
\mathbb{E}\big(e^{(\lambda s+(1-\lambda)t)X}\big)\leq\mathbb{E}(e^{sX})^\lambda\,\mathbb{E}(e^{tX})^{1-\lambda} .
$$

So $\lambda s+(1-\lambda)t\in I_X$, and the logarithm of this inequality is the convexity of $K_X$. (2) Let $\delta>0$ with
$t-\delta,t+\delta\in I_X$. Since $\delta^n|x|^n/n!\leq e^{\delta|x|}\leq e^{\delta x}+e^{-\delta x}$, we have
$|X|^ne^{tX}\leq n!\,\delta^{-n}(e^{(t+\delta)X}+e^{(t-\delta)X})$. (3) This is clear. (4) The variables $e^{tX}$ and $e^{tY}$ are
independent and integrable, and {prf:ref}`thm-expectation-of-independent-product` applies.
:::

:::{prf:theorem} The moment generating function is holomorphic
:label: thm-holomorphic-moment-generating-function

Let $X$ be a real random variable, and let $J$ be the interior of $I_X$. For all complex numbers $z$ with $\operatorname{Re}z\in J$ the
variable $e^{zX}$ is integrable, and $M_X(z)=\mathbb{E}(e^{zX})$ is a holomorphic function on the strip
$\{z\in\mathbb{C}:\operatorname{Re}z\in J\}$ with the derivatives

$$
M_X^{(n)}(z)=\mathbb{E}(X^ne^{zX})\qquad(n\geq0) .
$$

If $(-r,r)\subseteq I_X$ for some $r>0$, then $\mathbb{E}(X^n)=M_X^{(n)}(0)$ for all $n$, and
$M_X(z)=\sum_{n\geq0}\mathbb{E}(X^n)\frac{z^n}{n!}$ for $|z|<r$.
:::

:::{prf:proof}
Since $|e^{zX}|=e^{\operatorname{Re}(z)X}$, the variable $e^{zX}$ is integrable. Let $t=\operatorname{Re}z$ and let $r>0$ with
$(t-r,t+r)\subseteq I_X$. For a complex number $h$ with $|h|<r$ we have

$$
\sum_{n\geq0}\Big|\frac{h^n}{n!}X^ne^{zX}\Big|=e^{|h||X|}e^{tX}\leq e^{(t+|h|)X}+e^{(t-|h|)X},
$$

which is integrable. So the series $e^{(z+h)X}=\sum_n\frac{h^n}{n!}X^ne^{zX}$ can be integrated term by term, by the theorem on dominated
convergence for its partial sums:

$$
M_X(z+h)=\sum_{n\geq0}\mathbb{E}(X^ne^{zX})\frac{h^n}{n!}\qquad(|h|<r) .
$$

So $M_X$ is the sum of a power series near every point of the strip, and the coefficients give the derivatives. The last claim is the case
$z=0$.
:::

:::{prf:theorem} Uniqueness theorem for moment generating functions
:label: thm-uniqueness-moment-generating-functions

Let $X$ and $Y$ be real random variables, possibly on different probability spaces, whose moment generating functions are finite and equal
on a nonempty open interval $J$. Then $X$ and $Y$ are identically distributed.
:::

:::{prf:proof}
The functions $M_X$ and $M_Y$ are holomorphic on the strip $\{\operatorname{Re}z\in J\}$, which is connected, and equal on $J$. So they
are equal on the strip. Let $t\in J$ and $c=M_X(t)$. Let $\mu$ and $\nu$ be the distributions of $X$ and $Y$. The measures $\mu'$ and
$\nu'$ with the density $x\mapsto e^{tx}/c$ with respect to $\mu$ and $\nu$ are probability measures, and their characteristic functions
are $u\mapsto M_X(t+iu)/c$ and $u\mapsto M_Y(t+iu)/c$. These are equal, so $\mu'=\nu'$ by
{prf:ref}`thm-uniqueness-characteristic-functions`. The density is positive, and $\mu$ and $\nu$ have the density $x\mapsto ce^{-tx}$
with respect to $\mu'=\nu'$. So $\mu=\nu$.
:::

(sec-mgf-bounds)=
## Exponential bounds

:::{prf:proposition} Chernoff's bound
:label: prop-chernoff-bound

Let $X$ be a real random variable, let $a$ be a real number, and let $t\in I_X$. If $t\geq0$, then $P(X\geq a)\leq e^{-ta}M_X(t)$. If
$t\leq0$, then $P(X\leq a)\leq e^{-ta}M_X(t)$.
:::

:::{prf:proof}
In both cases the event is contained in $\{e^{tX}\geq e^{ta}\}$, and Markov's inequality for $e^{tX}$ applies.
:::

:::{prf:definition} Exponentially tilted measure
:label: def-tilted-measure

Let $X$ be a real random variable and $t\in I_X$. The *exponentially tilted measure* $P_t$ is the probability measure on
$(\Omega,\mathcal{F})$ with the density $e^{tX}/M_X(t)$ with respect to $P$. We write $\mathbb{E}_t$ and $\operatorname{Var}_t$ for the
expectation and the variance with respect to $P_t$.
:::

The density is positive, so $P_t$ and $P$ have the same null sets.

:::{prf:proposition} Cumulants and tilted measures
:label: prop-cumulants-and-tilted-measures

Let $X$ be a real random variable, and let $t$ be in the interior of $I_X$. Then $X$ is square integrable with respect to $P_t$, and

$$
K_X'(t)=\mathbb{E}_t(X),\qquad K_X''(t)=\operatorname{Var}_t(X) .
$$

If $0$ is in the interior of $I_X$, then $K_X'(0)=\mathbb{E}(X)$ and $K_X''(0)=\operatorname{Var}(X)$.
:::

:::{prf:proof}
By {prf:ref}`thm-holomorphic-moment-generating-function` $\mathbb{E}_t(X^n)=\mathbb{E}(X^ne^{tX})/M_X(t)=M_X^{(n)}(t)/M_X(t)$ for all
$n\geq0$. Now $K_X'=M_X'/M_X$ and $K_X''=M_X''/M_X-(M_X'/M_X)^2$, and {prf:ref}`prop-rules-for-variance`(1) gives the claim.
:::

:::{prf:lemma} Hoeffding's lemma
:label: lem-hoeffding-lemma

Let $a\leq b$ be real numbers, and let $X$ be a random variable with $a\leq X\leq b$ almost surely. Then for all real numbers $t$

$$
\mathbb{E}\big(e^{t(X-\mathbb{E}(X))}\big)\leq e^{t^2(b-a)^2/8} .
$$
:::

:::{prf:proof}
Since $X$ is bounded, $I_X=\mathbb{R}$. Let $L(t)=K_X(t)-t\,\mathbb{E}(X)$, which is the logarithm of the left side. By
{prf:ref}`prop-cumulants-and-tilted-measures` $L(0)=L'(0)=0$ and $L''(t)=\operatorname{Var}_t(X)$. Also $a\leq X\leq b$ holds
almost surely for $P_t$. So $L''(t)\leq\frac{(b-a)^2}4$ by {prf:ref}`thm-variance-of-bounded-variables`, and Taylor's formula gives
$L(t)\leq\frac{t^2}{2}\cdot\frac{(b-a)^2}{4}$.
:::

:::{prf:definition} Sub-Gaussian random variables
:label: def-sub-gaussian

Let $c\geq0$. A real random variable $X$ is *sub-Gaussian* with the parameter $c$ if $\mathbb{E}(e^{tX})\leq e^{ct^2/2}$ for all real
numbers $t$.
:::

:::{prf:proposition} Rules for sub-Gaussian random variables
:label: prop-rules-for-sub-gaussian-variables

Let $X$ and $Y$ be sub-Gaussian random variables with the parameters $c$ and $d$.

1. $\mathbb{E}(X)=0$ and $\operatorname{Var}(X)\leq c$.
1. For a real number $a$ the variable $aX$ is sub-Gaussian with the parameter $a^2c$.
1. If $X$ and $Y$ are independent, then $X+Y$ is sub-Gaussian with the parameter $c+d$.
1. In general $X+Y$ is sub-Gaussian with the parameter $(\sqrt c+\sqrt d)^2$.
1. If $c>0$ and $a\geq0$, then $P(X\geq a)\leq e^{-a^2/(2c)}$ and $P(|X|\geq a)\leq2e^{-a^2/(2c)}$.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-holomorphic-moment-generating-function` $M_X(t)=1+\mathbb{E}(X)t+\frac12\mathbb{E}(X^2)t^2+O(|t|^3)$ for $t\to0$,
and this is at most $1+\frac12ct^2+O(t^4)$. Division by $t>0$ and by $t<0$ gives $\mathbb{E}(X)=0$, and then division by $t^2$ gives
$\mathbb{E}(X^2)\leq c$. (2) This is clear, and (3) follows from {prf:ref}`prop-rules-for-moment-generating-functions`(4). (4) If
$c=0$, then $X=0$ almost surely by (1), and similarly for $d=0$. Let $c,d>0$, and let $s=\sqrt c+\sqrt d$, $p=s/\sqrt c$, and
$q=s/\sqrt d$. Then $\frac1p+\frac1q=1$, and Hölder's inequality gives

$$
\mathbb{E}(e^{t(X+Y)})\leq\mathbb{E}(e^{ptX})^{1/p}\,\mathbb{E}(e^{qtY})^{1/q}\leq e^{(pc+qd)t^2/2},
$$

where $pc+qd=s\sqrt c+s\sqrt d=s^2$. (5) By {prf:ref}`prop-chernoff-bound` $P(X\geq a)\leq e^{-ta+ct^2/2}$ for all $t\geq0$, and
for $t=a/c$ the exponent is $-a^2/(2c)$. By (2) the same holds for $-X$.
:::

:::{prf:theorem} Hoeffding's inequality
:label: thm-hoeffding-inequality

Let $X_1,\dots,X_n$ be independent random variables with $a_i\leq X_i\leq b_i$ almost surely for real numbers $a_i\leq b_i$, let
$S=X_1+\dots+X_n$, and let $D=\sum_{i=1}^n(b_i-a_i)^2$ be positive. Then for all $x\geq0$

$$
P(S-\mathbb{E}(S)\geq x)\leq e^{-2x^2/D}\qquad\text{and}\qquad P(|S-\mathbb{E}(S)|\geq x)\leq2e^{-2x^2/D} .
$$
:::

:::{prf:proof}
By {prf:ref}`lem-hoeffding-lemma` $X_i-\mathbb{E}(X_i)$ is sub-Gaussian with the parameter $\frac{(b_i-a_i)^2}4$. By
{prf:ref}`prop-rules-for-sub-gaussian-variables`(3) and induction $S-\mathbb{E}(S)$ is sub-Gaussian with the parameter $\frac D4$,
and part (5) gives the claim.
:::

:::{prf:example} Tosses of a coin
:label: ex-coin-tosses-exponential-bound

Let $S$ be the number of heads in $n$ independent tosses of a fair coin. Then $S$ is a sum of $n$ independent variables with the values
$0$ and $1$, each with the expectation $\frac12$ and the variance $\frac14$. For $\varepsilon>0$ Hoeffding's inequality gives

$$
P\Big(\Big|\frac Sn-\frac12\Big|\geq\varepsilon\Big)\leq2e^{-2n\varepsilon^2},
$$

and Chebyshev's inequality gives the bound $\frac1{4n\varepsilon^2}$. For $n=1000$ and $\varepsilon=\frac1{10}$ the first bound is
$2e^{-20}<10^{-8}$, and the second one is $\frac1{40}$.
:::

% history

In 1938 Cramér studied the probability that a sum of $n$ independent variables with the same distribution exceeds its expectation by a
multiple of $n$, where the central limit theorem says nothing. The condition is that the moment generating function is finite near $0$.
Cramér replaces the distribution by the one with the density $e^{tx}/M_X(t)$, and shows that its expectation and its variance are the
first two derivatives of the cumulant generating function (pp. 6–9 of {cite}`Cramer1938`). The same transformation had been used by Esscher in
1932 in the theory of risk, as Cramér says (p. 7 of {cite}`Cramer1938`); we have not read Esscher's paper for this page. The result is an
asymptotic formula for the probability, which decreases exponentially in $n$ (Theorem 6, p. 16 of {cite}`Cramer1938`). We have read this paper
in Touchette's English translation, and the pages are those of the translation.

Curtiss remarked in 1942 that moment generating functions were in wide use among statisticians, but that the uniqueness theorem and the
limit theorem for them were hard to find in print, and proved both (Theorems 1 and 3, pp. 431–432 of {cite}`Curtiss1942`). The proof of
{prf:ref}`thm-uniqueness-moment-generating-functions` is that of Curtiss, with a tilted measure for an interval that does not contain
$0$.

Chernoff proved in 1952 that $P(S\geq na)\leq\big(\inf_te^{-ta}M_X(t)\big)^n$ for a sum $S$ of $n$ independent variables with the
distribution of $X$ and for $a\geq\mathbb{E}(X)$, and that no smaller number has this property for all $n$ (Theorem 1,
p. 495 of {cite}`Chernoff1952`). Hoeffding reports that the method, which bounds the probability by the expectation of an exponential function, was
apparently used first by S. N. Bernstein (p. 14 of {cite}`Hoeffding1963`). Boucheron, Lugosi, and Massart name Bernstein, Craig, Uspensky,
Chernoff, Okamoto, Bennett, and Hoeffding as the pioneers of such inequalities (Section 2.12, p. 45 of {cite}`BoucheronLugosiMassart2013`).
Hoeffding's paper of 1963 contains the lemma ((4.16), p. 22 of {cite}`Hoeffding1963`) and the inequality (Theorem 2, p. 16 of {cite}`Hoeffding1963`)
that bear this name. Hoeffding's inequality needs only the bounds of the variables, and not their variances.

Kahane called a centred random variable sub-Gaussian (“sous-gaussienne”) in 1960 if $\mathbb{E}(e^{tX})\leq e^{\tau^2t^2/2}$ for some
$\tau$ and all real $t$, and used such variables for random Fourier series (p. 4 of {cite}`Kahane1960`).

The text follows Billingsley (Section 21 of {cite}`Billingsley1995`), Boucheron, Lugosi, and Massart
(Chapter 2 of {cite}`BoucheronLugosiMassart2013`), and Mathlib.

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/Probability/Moments`: the files
`Basic.lean`, `IntegrableExpMul.lean`, `MGFAnalytic.lean`, `ComplexMGF.lean`,
`Tilted.lean`, and `SubGaussian.lean`; and to the file `Mathlib/MeasureTheory/Measure/Tilted.lean`. All of
them are by Rémy Degenne.
