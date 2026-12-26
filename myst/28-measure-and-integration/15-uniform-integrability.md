(sec-uniform-integrability)=
# Uniform integrability

If a sequence of integrable functions converges almost everywhere, the integrals need not converge to the integral of the limit, because
mass can be concentrated on smaller and smaller sets, or can escape to infinity. A family of functions is uniformly integrable if neither
of these can happen, uniformly over the family. The dominated convergence theorem gives a sufficient condition for the convergence of the
integrals; uniform integrability is the condition that is also necessary. Its precise form is Vitali's convergence theorem, which says
when a sequence that converges in measure converges in the mean of order $p$. This page proves the theorem for all exponents $p>0$ and on
all measure spaces.

This page contains, as its main results, the equivalent forms of uniform integrability
({prf:ref}`thm-criteria-for-uniform-integrability`), the criterion of de la Vallée Poussin
({prf:ref}`thm-vallee-poussin-criterion`), and Vitali's convergence theorem ({prf:ref}`thm-vitali-convergence`).

It also contains the definition ({prf:ref}`def-uniform-integrability`); examples ({prf:ref}`ex-uniform-integrability`); the
operations on families of functions that preserve uniform integrability ({prf:ref}`prop-stability-of-uniform-integrability`); and
Scheffé's lemma on the convergence of densities ({prf:ref}`cor-scheffe-lemma`).

**Conventions.** On this page $(X,\mathcal{A},\mu)$ is a measure space and $E$ is a normed space over $\mathbb{R}$ or
$\mathbb{C}$. All functions $X\to E$ are assumed to be strongly measurable ({prf:ref}`def-strongly-measurable-map`). For
$E=\mathbb{R}$ and $E=\mathbb{C}$ these are the measurable functions. The function $x\mapsto\|f(x)\|$ is written $\|f\|$, and
$t^+=\max(t,0)$ for $t\in\mathbb{R}$. Integrals of nonnegative measurable functions may be infinite.

(sec-ui-definition)=
## Definition and equivalent forms

:::{prf:definition} Uniformly integrable families
:label: def-uniform-integrability

Let $(f_i)_{i\in I}$ be a family of strongly measurable functions $X\to E$.

1. The family is *uniformly integrable* if for every $\varepsilon>0$ there are a measurable set $A$ of finite measure and a number
   $M\geq0$ such that

   $$
   \int(\|f_i\|-M1_A)^+\,d\mu\leq\varepsilon\qquad\text{for every }i\in I.
   $$

1. It has *uniformly absolutely continuous integrals* if for every $\varepsilon>0$ there is $\delta>0$ such that
   $\int_B\|f_i\|\,d\mu\leq\varepsilon$ for every $i\in I$ and every measurable set $B$ with $\mu(B)\leq\delta$.
1. It is *uniformly tight* if for every $\varepsilon>0$ there is a measurable set $A$ of finite measure such that
   $\int_{X\setminus A}\|f_i\|\,d\mu\leq\varepsilon$ for every $i\in I$.

For $p>0$ the family is *uniformly integrable of order $p$* if the family of the functions $\|f_i\|^p$ is uniformly integrable.
:::

If $\mu$ is finite, then every family is uniformly tight. For finite measures the condition in
{prf:ref}`thm-criteria-for-uniform-integrability`(d) is often taken as the definition of uniform integrability.

:::{prf:theorem} Equivalent forms of uniform integrability
:label: thm-criteria-for-uniform-integrability

Let $(f_i)_{i\in I}$ be a family of strongly measurable functions $X\to E$. The following are equivalent:

- (a) the family is uniformly integrable;
- (b) the family has uniformly absolutely continuous integrals, it is uniformly tight, and $\sup_i\int\|f_i\|\,d\mu<\infty$;
- (c) for every $\varepsilon>0$ there is a measurable function $g\colon X\to[0,\infty)$ with $\int g\,d\mu<\infty$ such that
   $\int(\|f_i\|-g)^+\,d\mu\leq\varepsilon$ for every $i\in I$.

If $\mu$ is finite, they are also equivalent to the following condition:

- (d) for every $\varepsilon>0$ there is $M\geq0$ such that $\int_{\{\|f_i\|\geq M\}}\|f_i\|\,d\mu\leq\varepsilon$ for every
   $i\in I$.

If $\mu$ is atomless, then the condition $\sup_i\int\|f_i\|\,d\mu<\infty$ in (b) can be omitted.
:::

:::{prf:proof}
(a) implies (c) with $g=M1_A$.

(c) implies (b). Let $\varepsilon>0$, and let $g$ be as in (c). Then $\|f_i\|\leq g+(\|f_i\|-g)^+$, and so
$\int_B\|f_i\|\,d\mu\leq\int_Bg\,d\mu+\varepsilon$ for every measurable set $B$. For $B=X$ this shows that the integrals are bounded. By
{prf:ref}`prop-integral-absolute-continuity` there are $\delta>0$ and a set $A$ of finite measure with $\int_Bg\,d\mu<\varepsilon$
if $\mu(B)<\delta$, and with $\int_{X\setminus A}g\,d\mu<\varepsilon$. Hence $\int_B\|f_i\|\,d\mu\leq2\varepsilon$ for every $i$ if
$\mu(B)\leq\delta/2$ or $B=X\setminus A$.

(b) implies (a). Let $\varepsilon>0$, let $\delta$ and $A$ be as in {prf:ref}`def-uniform-integrability`(2) and (3), and let $C>0$
be a number with $\int\|f_i\|\,d\mu\leq C$ for every $i$. Let $M=C/\delta$ and $B_i=\{\|f_i\|\geq M\}$. By Markov's inequality
({prf:ref}`prop-markov-inequality`) we have $\mu(B_i)\leq C/M=\delta$. At the points outside $B_i\cup(X\setminus A)$ the function
$(\|f_i\|-M1_A)^+$ is $0$. Therefore

$$
\int(\|f_i\|-M1_A)^+\,d\mu\leq\int_{B_i}\|f_i\|\,d\mu+\int_{X\setminus A}\|f_i\|\,d\mu\leq2\varepsilon.
$$

Let $\mu$ be finite. If (b) holds, then with the numbers $\delta$ and $M$ of the last paragraph
$\int_{\{\|f_i\|\geq M\}}\|f_i\|\,d\mu\leq\varepsilon$ for every $i$, which is (d). Conversely,
$(\|f_i\|-M)^+\leq1_{\{\|f_i\|\geq M\}}\|f_i\|$, so (d) implies (a) with $A=X$.

Finally, let $\mu$ be atomless, and suppose that the family is uniformly tight and has uniformly absolutely continuous integrals. Let
$\delta$ and $A$ be as in the definition for $\varepsilon=1$. By {prf:ref}`cor-atomless-partitions`(1) the set $A$ is the union of
finitely many measurable sets $A_1,\dots,A_m$ of measure at most $\delta$. Hence
$\int\|f_i\|\,d\mu\leq1+\sum_{j\leq m}\int_{A_j}\|f_i\|\,d\mu\leq1+m$ for every $i$.
:::

:::{prf:example} Three ways to fail, and a family without a majorant
:label: ex-uniform-integrability

Consider Lebesgue measure on $(0,\infty)$, and for $n\geq1$ the following functions.

1. The functions $n1_{(0,1/n)}$ have integral $1$ and are uniformly tight, but their integrals are not uniformly absolutely continuous.
1. The functions $1_{(n,n+1]}$ have integral $1$ and uniformly absolutely continuous integrals, but they are not uniformly tight. The
   same holds for the functions $\frac1n1_{(0,n]}$, which converge to $0$ uniformly.
1. On a set with one element of measure $1$, all sequences of functions have uniformly absolutely continuous integrals (with
   $\delta<1$) and are uniformly tight. The constant functions $n$ show that the last condition in
   {prf:ref}`thm-criteria-for-uniform-integrability`(b) cannot be omitted if $\mu$ has atoms.
1. Let $a_n=n/\log(n+1)$ and $f_n=a_n1_{(1/(n+1),1/n]}$. Then $\int f_n\,d\mu=1/((n+1)\log(n+1))$ tends to $0$. For every
   $\varepsilon>0$ only finitely many of these integrals are greater than $\varepsilon$, so the family is uniformly integrable: condition
   (c) of {prf:ref}`thm-criteria-for-uniform-integrability` is satisfied by the sum $g$ of these finitely many functions. But a function
   $g\geq0$ with $f_n\leq g$ almost everywhere for every $n$ has the integral $\int g\,d\mu\geq\sum_n\int f_n\,d\mu=\infty$. So the
   dominated convergence theorem does not apply to the sequence $(f_n)$.
:::

(sec-ui-operations)=
## Operations and the criterion of de la Vallée Poussin

:::{prf:proposition} Operations on uniformly integrable families
:label: prop-stability-of-uniform-integrability

Let $(f_i)_{i\in I}$ and $(h_j)_{j\in J}$ be uniformly integrable families of functions $X\to E$.

1. If $g\colon X\to[0,\infty)$ is measurable with $\int g\,d\mu<\infty$, then every family of strongly measurable functions $f$ with
   $\|f\|\leq g$ almost everywhere is uniformly integrable. In particular every finite family of functions with $\int\|f\|\,d\mu<\infty$ is
   uniformly integrable.
1. Let $c\geq0$. The family of all functions $af_i+bh_j$ with $i\in I$, $j\in J$, and scalars $a$, $b$ with $|a|,|b|\leq c$ is
   uniformly integrable, and so is the family that consists of all $f_i$ and all $h_j$.
1. The family of all strongly measurable functions $f$ for which there are a finite set $I_0\subseteq I$ and numbers $c_i\geq0$ for
   $i\in I_0$ with

   $$
   \sum_{i\in I_0}c_i=1\qquad\text{and}\qquad\|f\|\leq\sum_{i\in I_0}c_i\|f_i\|\text{ almost everywhere}
   $$

   is uniformly integrable. In particular the means $\frac1n(f_1+\dots+f_n)$ of a uniformly integrable sequence $(f_n)$ form a uniformly
   integrable sequence.
1. The family of all strongly measurable functions $f$ that are the limit, almost everywhere or in measure, of a sequence of members of
   the family $(f_i)$ is uniformly integrable.
:::

:::{prf:proof}
We use the condition (c) of {prf:ref}`thm-criteria-for-uniform-integrability`.

(1) The condition holds with the given function $g$ for every $\varepsilon$. For a finite family take the sum of the functions $\|f\|$.

(2) Let $\varepsilon>0$, and let $g$ and $k$ be functions as in (c) for the two families. Then

$$
(\|af_i+bh_j\|-cg-ck)^+\leq c(\|f_i\|-g)^++c(\|h_j\|-k)^+,
$$

and the integral of the right-hand side is at most $2c\varepsilon$. For the family that consists of all $f_i$ and all $h_j$ the function
$g+k$ satisfies the condition.

(3) Let $g$ be as in (c) for the family $(f_i)$. Since $\sum_ic_i=1$ and $t\mapsto t^+$ is increasing and satisfies $(s+t)^+\leq s^++t^+$,
we have $(\|f\|-g)^+\leq\sum_ic_i(\|f_i\|-g)^+$ almost everywhere, and the integral of this sum is at most $\varepsilon$.

(4) By {prf:ref}`thm-subsequences-in-measure`(2) it is enough to consider limits almost everywhere. Let $f_{i_n}\to f$ almost
everywhere, and let $g$ be as in (c) for the family $(f_i)$. Then $(\|f_{i_n}\|-g)^+\to(\|f\|-g)^+$ almost everywhere, and
$\int(\|f\|-g)^+\,d\mu\leq\varepsilon$ by Fatou's lemma ({prf:ref}`thm-fatou`).
:::

:::{prf:theorem} Criterion of de la Vallée Poussin
:label: thm-vallee-poussin-criterion

Let $\mu$ be finite, and let $(f_i)_{i\in I}$ be a family of strongly measurable functions $X\to E$. The family is uniformly integrable if
and only if there is an increasing function $\varphi\colon[0,\infty)\to[0,\infty)$ with

$$
\lim_{t\to\infty}\frac{\varphi(t)}t=\infty\qquad\text{and}\qquad\sup_{i\in I}\int\varphi(\|f_i\|)\,d\mu<\infty.
$$

In this case $\varphi$ can be chosen to be convex and continuous. In particular the family is uniformly integrable if there is $q>1$ with
$\sup_i\int\|f_i\|^q\,d\mu<\infty$.
:::

:::{prf:proof}
Let $\varphi$ be such a function, let $C>0$ be a number with $\int\varphi(\|f_i\|)\,d\mu\leq C$ for every $i$, and let $\varepsilon>0$.
There is $M$ with $\varphi(t)\geq\frac C\varepsilon t$ for $t\geq M$. Hence

$$
\int_{\{\|f_i\|\geq M\}}\|f_i\|\,d\mu\leq\frac\varepsilon C\int\varphi(\|f_i\|)\,d\mu\leq\varepsilon\qquad(i\in I),
$$

and the family is uniformly integrable by {prf:ref}`thm-criteria-for-uniform-integrability`(d). For $\varphi(t)=t^q$ with $q>1$ this is
the last claim.

Conversely, let the family be uniformly integrable. For every $k\geq1$ there is $M_k\geq0$ with $\int(\|f_i\|-M_k)^+\,d\mu\leq2^{-k}$ for
every $i$, by the definition. We may assume that the numbers $M_k$ increase and tend to $\infty$. Let $\varphi(t)=\sum_k(t-M_k)^+$ for
$t\geq0$. On every bounded interval only finitely many terms are not $0$, so $\varphi$ is finite, continuous, convex, and increasing. For
every $m$ and $t>0$ we have $\varphi(t)/t\geq\sum_{k\leq m}(1-M_k/t)$, which tends to $m$ as $t\to\infty$. So $\varphi(t)/t\to\infty$. By
{prf:ref}`thm-integral-monotone-convergence` we have $\int\varphi(\|f_i\|)\,d\mu=\sum_k\int(\|f_i\|-M_k)^+\,d\mu\leq1$ for every $i$.
:::

(sec-ui-convergence)=
## Convergence in the mean

:::{prf:theorem} Vitali's convergence theorem
:label: thm-vitali-convergence

Let $p>0$, and let $f$ and $f_1,f_2,\dots$ be strongly measurable functions $X\to E$ with $\int\|f_n\|^p\,d\mu<\infty$ for every $n$.
Suppose that $f_n\to f$ almost everywhere or in measure. The following are equivalent:

- (a) $\int\|f\|^p\,d\mu<\infty$ and $\int\|f_n-f\|^p\,d\mu\to0$;
- (b) the family of the functions $\|f_n\|^p$ with $n\geq1$ is uniformly integrable;
- (c) $\int\|f\|^p\,d\mu<\infty$ and $\int\|f_n\|^p\,d\mu\to\int\|f\|^p\,d\mu$.

Without the assumption on the convergence of $(f_n)$, condition (a) implies that $f_n\to f$ in measure.
:::

:::{prf:proof}
The last claim is {prf:ref}`prop-limits-of-integrals-in-measure`(1). For $s,t\geq0$ we use the inequality
$(s+t)^p\leq2^p\max(s,t)^p\leq2^p(s^p+t^p)$. We also use that every subsequence of $(f_n)$ has a subsequence that converges to $f$ almost
everywhere, which is clear if $f_n\to f$ almost everywhere, and which is {prf:ref}`thm-subsequences-in-measure`(2) otherwise.

(a) implies (b). Let $\varepsilon>0$. By the inequality $\|f_n\|^p\leq2^p\|f_n-f\|^p+2^p\|f\|^p$. There is $m$ with
$2^p\int\|f_n-f\|^p\,d\mu\leq\varepsilon$ for $n>m$. The function $g=2^p\|f\|^p+\|f_1\|^p+\dots+\|f_m\|^p$ has a finite integral, and
$\int(\|f_n\|^p-g)^+\,d\mu\leq\varepsilon$ for every $n$. So {prf:ref}`thm-criteria-for-uniform-integrability`(c) is satisfied.

(b) implies (a). The numbers $\int\|f_n\|^p\,d\mu$ are bounded by {prf:ref}`thm-criteria-for-uniform-integrability`, so
$\int\|f\|^p\,d\mu<\infty$ by {prf:ref}`thm-fatou`, applied to a subsequence that converges almost everywhere. Suppose that
$\int\|f_n-f\|^p\,d\mu$ does not tend to $0$. Then there are $\varepsilon>0$ and a subsequence $(f_{n_k})$ that converges to $f$ almost
everywhere with $\int\|f_{n_k}-f\|^p\,d\mu\geq3\varepsilon$ for every $k$. Let $h_k=\|f_{n_k}-f\|^p$. Since
$h_k\leq2^p\|f_{n_k}\|^p+2^p\|f\|^p$, the family $(h_k)$ is uniformly integrable by
{prf:ref}`prop-stability-of-uniform-integrability`(1)–(3). So there is a measurable function $g\geq0$ with $\int g\,d\mu<\infty$
and $\int(h_k-g)^+\,d\mu\leq\varepsilon$ for every $k$. The functions $\min(h_k,g)$ are at most $g$, and they converge to $0$ almost
everywhere. Hence $\int\min(h_k,g)\,d\mu\to0$ by {prf:ref}`thm-dominated-convergence`. Since $h_k=\min(h_k,g)+(h_k-g)^+$, we get
$\int h_k\,d\mu\leq2\varepsilon$ for large $k$, a contradiction.

(b) implies (c). By the implication that was just proved, $\int\|f\|^p\,d\mu<\infty$. It is enough to show that every subsequence of
$(f_n)$ has a subsequence $(f_{n_k})$ with $\int\|f_{n_k}\|^p\,d\mu\to\int\|f\|^p\,d\mu$. We choose it such that $f_{n_k}\to f$ almost
everywhere. Then the functions $\|f_{n_k}\|^p$ are real-valued, uniformly integrable, and converge to $\|f\|^p$ almost everywhere. By the
implication from (b) to (a) for these functions and the exponent $1$, we have $\int\big|\|f_{n_k}\|^p-\|f\|^p\big|\,d\mu\to0$.

(c) implies (a). Again it is enough to consider a subsequence with $f_{n_k}\to f$ almost everywhere. The functions

$$
2^p\big(\|f_{n_k}\|^p+\|f\|^p\big)-\|f_{n_k}-f\|^p
$$

are nonnegative and converge to $2^{p+1}\|f\|^p$ almost everywhere. By (c) and {prf:ref}`thm-fatou`,

$$
2^{p+1}\int\|f\|^p\,d\mu\leq2^{p+1}\int\|f\|^p\,d\mu-\limsup_{k\to\infty}\int\|f_{n_k}-f\|^p\,d\mu.
$$

Since $\int\|f\|^p\,d\mu$ is finite, $\int\|f_{n_k}-f\|^p\,d\mu\to0$.
:::

For $1<p<\infty$ the implication from (c) to (a) says that a sequence in $L^p(\mu)$ which converges almost everywhere and whose norms
converge to the norm of the limit converges in $L^p(\mu)$. There is a similar statement for weak convergence
({prf:ref}`prop-uniformly-convex-kadec`), which fails for $p=1$.

:::{prf:corollary} Scheffé's lemma
:label: cor-scheffe-lemma

Let $f$ and $f_1,f_2,\dots$ be measurable functions $X\to[0,\infty)$ with $f_n\to f$ almost everywhere, $\int f\,d\mu<\infty$, and
$\int f_n\,d\mu\to\int f\,d\mu$. Then $\int|f_n-f|\,d\mu\to0$, and

$$
\sup_{A\in\mathcal{A}}\Big|\int_Af_n\,d\mu-\int_Af\,d\mu\Big|\to0.
$$
:::

:::{prf:proof}
The integrals $\int f_n\,d\mu$ are finite for all large $n$, and {prf:ref}`thm-vitali-convergence` with $p=1$ gives the first claim.
The second one follows, since the supremum is at most $\int|f_n-f|\,d\mu$.
:::

In particular, if probability measures $\nu_n$ and $\nu$ have the densities $f_n$ and $f$ with respect to $\mu$, and $f_n\to f$ almost
everywhere, then $\nu_n(A)\to\nu(A)$ uniformly for all $A\in\mathcal{A}$.

% history

Vitali called the integrals of a family of functions equi-absolutely continuous if the condition in
{prf:ref}`def-uniform-integrability`(2) holds, in a memoir of 1907 on the integration of series (p. 138 of {cite}`Vitali1907`). Its main
theorem concerns a convergent series of integrable functions on a set of finite measure: the series can be integrated term by term on
every measurable subset if and only if the integrals of its partial sums are equi-absolutely continuous (§7 of {cite}`Vitali1907`). De la
Vallée Poussin gave a new account of these results in 1915. He proved the necessity in a simple way for functions that are nonnegative,
described the condition by the sets on which the functions are large, and found the criterion with a function that grows faster than the
identity, in both directions (nos. 12–23, pp. 445–452 of {cite}`ValleePoussin1915`).

The definition for arbitrary measures in the text is the one of Fremlin (246A of {cite}`Fremlin2003`), whose treatise has the operations of
{prf:ref}`prop-stability-of-uniform-integrability` and further equivalent conditions. The formulation of
{prf:ref}`thm-vitali-convergence` for all exponents $p>0$ is the one of Kallenberg for random variables
(Theorem 5.12 of {cite}`Kallenberg2021`). For finite measures much of this is in exercises of the book of Cohn
(Exercises 4.2.12–4.2.16 of {cite}`Cohn2013`). Billingsley calls {prf:ref}`cor-scheffe-lemma` Scheffé's theorem
(Theorem 16.12 of {cite}`Billingsley1995`).

Scheffé proved the corollary in 1947 for probability densities on Euclidean spaces (pp. 435–437 of {cite}`Scheffe1947`). His proof applies the
dominated convergence theorem to the functions $(f-f_n)^+$, which are at most $f$. In a footnote he quotes a remark of A. P. Morse, that
the theorem should at least be an easy corollary of more general results known in measure theory.

% formalisation-note

The formalisation links on this page point to Mathlib, where a family with uniformly absolutely continuous integrals is called
`UnifIntegrable`, and `UniformIntegrable` if its integrals are also bounded. These notions and the convergence theorem
for finite measures are in `Mathlib/MeasureTheory/Function/UniformIntegrable.lean` (by Kexing Ying), and the general theorem is
in `Mathlib/MeasureTheory/Function/UnifTight.lean` (by Igor Khavkine).
