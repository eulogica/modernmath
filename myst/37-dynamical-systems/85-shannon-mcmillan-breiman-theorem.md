(sec-shannon-mcmillan-breiman-theorem)=
# The Shannon–McMillan–Breiman theorem

The Shannon–McMillan–Breiman theorem says that for an ergodic map that preserves a probability measure, and for almost every starting point,
the probability of the observed sequence decreases with its length at an exponential rate, which is the entropy of the map with respect to
the observed finite partition.

For example, toss a coin that shows heads with the probability $\frac14$ and tails with the probability $\frac34$. In a long sequence of $n$
tosses about a quarter are heads. So the sequence that occurs has, up to a factor $e^{o(n)}$, the probability
$(\frac14)^{n/4}(\frac34)^{3n/4}=e^{-nh}$ with $h=\frac14\log4+\frac34\log\frac43\approx0.562$. There are only about $e^{nh}$ such sequences
among the $2^n$ possible ones, but nearly all of the probability belongs to them. The single most probable sequence, without any heads, is
not one of them.

This page contains, as its main results, the Shannon–McMillan–Breiman theorem for ergodic maps and finite partitions, with convergence
almost everywhere and in $L^1$ ({prf:ref}`thm-shannon-mcmillan-breiman-theorem`); its form for maps that need not be ergodic and for
countable partitions of finite entropy ({prf:ref}`thm-convergence-of-the-mean-information`); and the asymptotic equipartition for ergodic
maps, by which, up to factors $e^{o(n)}$, most of the measure is divided among $e^{nh}$ atoms of the $n$th iterated partition, each of the
measure $e^{-nh}$ ({prf:ref}`cor-asymptotic-equipartition`).

It also contains the definition of the information functions ({prf:ref}`def-information-function`) and the rules for them
({prf:ref}`prop-rules-for-information-functions`), the information of a join ({prf:ref}`cor-information-of-a-join`), the information of an
iterated partition as a sum along the orbit ({prf:ref}`lem-information-of-iterated-partitions`), a maximal inequality for increasing
sequences of $\sigma$-algebras ({prf:ref}`lem-maximal-inequality-for-the-information`), the convergence of the information functions along
such a sequence almost everywhere ({prf:ref}`thm-convergence-of-information-functions`) and, for partitions of finite entropy, in $L^1$
({prf:ref}`cor-convergence-of-information-functions-in-the-mean`), and examples ({prf:ref}`ex-mean-information`).

**Conventions.** The conventions are those of [](#sec-entropy-of-partitions) and [](#sec-kolmogorov-sinai-entropy). In particular
$(X,\mathcal{A},\mu)$ is a probability space, $T\colon X\to X$ is a measurable map that preserves $\mu$ and that need not be bijective,
countable partitions are identified with measurable maps to a countable set, and $\xi^T_n$ is the iterated partition. For a countable
partition $\xi$ and $x\in X$ let $\xi[x]$ be the atom of $\xi$ that contains $x$. So $\xi^T_n[x]$ is the set of the points $y$ with
$\xi(T^k(y))=\xi(T^k(x))$ for $0\leq k<n$. We put $-\log0=\infty$, so that $-\log$ is a continuous map from $[0,1]$ to $[0,\infty]$, and
$\varphi(t)=-t\log t$ for $0\leq t\leq1$, with $\varphi(0)=0$. A function with values in $[0,\infty]$ and with a finite integral is finite
almost everywhere and is also regarded as an element of $L^1(\mu)$. Conditional probabilities are chosen with values in $[0,1]$. The
$\sigma$-algebra of the measurable sets $A$ with $T^{-1}(A)=A$ is $\mathcal{I}_T$ ({prf:ref}`def-invariant-sigma-algebra`).

(sec-smb-information)=
## Information functions

Learning that an event of the probability $p$ has occurred is an information of the amount $-\log p$: the less probable the event, the
larger the information, and for independent events the amounts are added. For a partition this gives a function whose mean value is the
entropy.

:::{prf:definition} Information function
:label: def-information-function

Let $\xi=(A_i)_{i\in I}$ be a countable partition of $X$, and let $\mathcal{G}\subseteq\mathcal{A}$ be a $\sigma$-algebra. The *information
function* of $\xi$ given $\mathcal{G}$ is the function $I_\mu(\xi\mid\mathcal{G})\colon X\to[0,\infty]$ with

$$
I_\mu(\xi\mid\mathcal{G})(x)=-\log\mu(A_i\mid\mathcal{G})(x)\qquad\text{for }x\in A_i,\ i\in I .
$$

It is determined up to equality almost everywhere. For $\mathcal{G}=\{\varnothing,X\}$ it is the function $I_\mu(\xi)$ with
$I_\mu(\xi)(x)=-\log\mu(\xi[x])$.
:::

For the $\sigma$-algebra of a countable partition $\eta$ we have

$$
I_\mu(\xi\mid\sigma(\eta))(x)=-\log\frac{\mu(\xi[x]\cap\eta[x])}{\mu(\eta[x])}
$$

for all $x$ with $\mu(\eta[x])>0$, and hence for almost every $x$.

:::{prf:proposition} Rules for information functions
:label: prop-rules-for-information-functions

Let $\xi$ and $\eta$ be countable partitions of $X$, and let $\mathcal{G}\subseteq\mathcal{A}$ be a $\sigma$-algebra.

1. The function $I_\mu(\xi\mid\mathcal{G})$ is finite almost everywhere, and
   $\int I_\mu(\xi\mid\mathcal{G})\,d\mu=H_\mu(\xi\mid\mathcal{G})$.
1. We have $I_\mu(\xi\vee\eta\mid\mathcal{G})=I_\mu(\xi\mid\mathcal{G})+I_\mu(\eta\mid\mathcal{G}\vee\sigma(\xi))$ almost everywhere.
1. We have $I_\mu(T^{-1}\xi\mid T^{-1}(\mathcal{G}))=I_\mu(\xi\mid\mathcal{G})\circ T$ almost everywhere.
:::

:::{prf:proof}
Let $\xi=(A_i)_{i\in I}$, $\eta=(B_j)_{j\in J}$, and $p_i=\mu(A_i\mid\mathcal{G})$. By
{prf:ref}`lem-conditional-probabilities-given-a-refined-sigma-algebra` we have $p_i>0$ almost everywhere on $A_i$.

(1) So $I_\mu(\xi\mid\mathcal{G})$ is finite almost everywhere. The function $-\log p_i$ is $\mathcal{G}$-measurable. By
{prf:ref}`thm-conditional-expectation-nonnegative`(2) the integral of $1_{A_i}\cdot(-\log p_i)$ is the integral of
$p_i\cdot(-\log p_i)=\varphi(p_i)$. We take the sum over $i\in I$ and get the claim.

(2) Let $i\in I$ and $j\in J$. By {prf:ref}`lem-conditional-probabilities-given-a-refined-sigma-algebra` we have
$\mu(B_j\mid\mathcal{G}\vee\sigma(\xi))\,p_i=\mu(A_i\cap B_j\mid\mathcal{G})$ almost everywhere on $A_i$. For almost every point of
$A_i\cap B_j$ the negative logarithms of the three numbers are the values of the three functions in (2).

(3) Let $A\in\mathcal{A}$. The function $\mu(A\mid\mathcal{G})\circ T$ is measurable for $T^{-1}(\mathcal{G})$, and for $G\in\mathcal{G}$

$$
\int_{T^{-1}(G)}\mu(A\mid\mathcal{G})\circ T\,d\mu=\int_G\mu(A\mid\mathcal{G})\,d\mu=\mu(A\cap G)=\mu(T^{-1}(A)\cap T^{-1}(G)) .
$$

So $\mu(T^{-1}(A)\mid T^{-1}(\mathcal{G}))=\mu(A\mid\mathcal{G})\circ T$ almost everywhere. For $A=A_i$ this gives (3) on the set
$T^{-1}(A_i)$.
:::

The integral of the equation in (2) is the chain rule for the entropy ({prf:ref}`thm-chain-rule-for-entropy`). For the trivial
$\sigma$-algebra the equation has the following form.

:::{prf:corollary} Information of a join
:label: cor-information-of-a-join

Let $\xi$ and $\eta$ be countable partitions of $X$. Then

$$
I_\mu(\xi\vee\eta)=I_\mu(\xi)+I_\mu(\eta\mid\sigma(\xi))\qquad\text{almost everywhere}.
$$
:::

:::{prf:proof}
This is {prf:ref}`prop-rules-for-information-functions`(2) for the trivial $\sigma$-algebra $\mathcal{G}=\{\varnothing,X\}$.
:::

By this corollary and {prf:ref}`prop-rules-for-information-functions`(3) the information of the first $n$ observations is a sum of $n$
terms. The term with the index $k$ is the information on the observation at the time $k$ given the following ones up to the time $n-1$.

:::{prf:lemma} Information of iterated partitions
:label: lem-information-of-iterated-partitions

Let $\xi$ be a countable partition of $X$. For $j\in\mathbb{N}$ let $\mathcal{G}_j$ be the $\sigma$-algebra that is generated by the sets
$T^{-k}(A)$ with $1\leq k\leq j$ and $A\in\sigma(\xi)$, and let $g_j=I_\mu(\xi\mid\mathcal{G}_j)$. For every $n\in\mathbb{N}$ we have

$$
I_\mu(\xi^T_n)=\sum_{k=0}^{n-1}g_{n-1-k}\circ T^k\qquad\text{almost everywhere}.
$$
:::

:::{prf:proof}
For $n=0$ both sides are $0$. Up to the names of the indices $\xi^T_{n+1}=T^{-1}\xi^T_n\vee\xi$, and $\sigma(T^{-1}\xi^T_n)=\mathcal{G}_n$.
So {prf:ref}`cor-information-of-a-join` and {prf:ref}`prop-rules-for-information-functions`(3), for the trivial $\sigma$-algebra
$\{\varnothing,X\}$, give

$$
I_\mu(\xi^T_{n+1})=I_\mu(T^{-1}\xi^T_n)+I_\mu(\xi\mid\mathcal{G}_n)=I_\mu(\xi^T_n)\circ T+g_n
$$

almost everywhere. If the claim holds for $n$, then it holds for $n+1$, because $T$ preserves $\mu$ and the preimages of null sets are null
sets.
:::

(sec-smb-increasing)=
## Increasing sigma-algebras

The sum in {prf:ref}`lem-information-of-iterated-partitions` is not an orbit sum of one function, and so the pointwise ergodic theorem does
not apply to it. But the functions $g_j$ converge. The generalised ergodic theorem that is used below ({prf:ref}`thm-maker-ergodic-theorem`)
also requires that they have a common integrable bound.

:::{prf:lemma} Maximal inequality for the information
:label: lem-maximal-inequality-for-the-information

Let $\mathcal{G}_0\subseteq\mathcal{G}_1\subseteq\cdots$ be $\sigma$-algebras contained in $\mathcal{A}$, and let $\xi$ be a countable
partition of $X$. Then

$$
\int\sup_{n\in\mathbb{N}}I_\mu(\xi\mid\mathcal{G}_n)\,d\mu\leq H_\mu(\xi)+1 .
$$
:::

:::{prf:proof}
Let $g$ be the supremum. Let $A$ be an atom of $\xi$ with $a=\mu(A)>0$, and let $q_n=\mu(A\mid\mathcal{G}_n)$. On $A$ we have
$g=\sup_n(-\log q_n)$. Let $t\geq0$, and let $E_n$ be the set of the points at which $q_n<e^{-t}$ and $q_k\geq e^{-t}$ for all $k<n$. These
sets are disjoint, and $E_n\in\mathcal{G}_n$. So

$$
\mu(A\cap\{g>t\})=\sum_{n\in\mathbb{N}}\mu(A\cap E_n)=\sum_{n\in\mathbb{N}}\int_{E_n}q_n\,d\mu\leq e^{-t}\sum_{n\in\mathbb{N}}\mu(E_n)\leq e^{-t} .
$$

In particular $g<\infty$ almost everywhere on $A$. The left-hand side is also at most $a$. Hence {prf:ref}`thm-layer-cake`(2) for the
function $1_Ag$ gives

$$
\int_Ag\,d\mu=\int_0^\infty\mu(A\cap\{g>t\})\,dt\leq\int_0^{-\log a}a\,dt+\int_{-\log a}^\infty e^{-t}\,dt=-a\log a+a .
$$

The atoms of measure $0$ contribute nothing. The sum of the right-hand sides over all atoms is $H_\mu(\xi)+1$.
:::

:::{prf:theorem} Convergence of the information functions
:label: thm-convergence-of-information-functions

Let $\mathcal{G}_0\subseteq\mathcal{G}_1\subseteq\cdots$ be $\sigma$-algebras contained in $\mathcal{A}$, let $\mathcal{G}_\infty$ be the
$\sigma$-algebra that is generated by their union, and let $\xi$ be a countable partition of $X$. Then

$$
I_\mu(\xi\mid\mathcal{G}_n)\to I_\mu(\xi\mid\mathcal{G}_\infty)\qquad\text{for }n\to\infty
$$

almost everywhere.
:::

:::{prf:proof}
Let $A$ be an atom of $\xi$. By Lévy's theorem ({prf:ref}`thm-levy-convergence-theorem`(1))
$\mu(A\mid\mathcal{G}_n)\to\mu(A\mid\mathcal{G}_\infty)$ almost everywhere. Since $-\log$ is continuous on $[0,1]$ with values in
$[0,\infty]$, the functions $I_\mu(\xi\mid\mathcal{G}_n)$ converge to $I_\mu(\xi\mid\mathcal{G}_\infty)$ almost everywhere on $A$. There are
only countably many atoms.
:::

If the partition has finite entropy, then the maximal inequality gives an integrable bound, and the functions also converge in the mean.

:::{prf:corollary} Convergence of the information functions in the mean
:label: cor-convergence-of-information-functions-in-the-mean

Let $\mathcal{G}_0\subseteq\mathcal{G}_1\subseteq\cdots$ be $\sigma$-algebras contained in $\mathcal{A}$, let $\mathcal{G}_\infty$ be the
$\sigma$-algebra that is generated by their union, and let $\xi$ be a countable partition of $X$ with $H_\mu(\xi)<\infty$. Then

$$
I_\mu(\xi\mid\mathcal{G}_n)\to I_\mu(\xi\mid\mathcal{G}_\infty)\qquad\text{for }n\to\infty
$$

in $L^1(\mu)$.
:::

:::{prf:proof}
The supremum of the functions $I_\mu(\xi\mid\mathcal{G}_n)$ is integrable by {prf:ref}`lem-maximal-inequality-for-the-information`. So the
claim follows from {prf:ref}`thm-convergence-of-information-functions` and the dominated convergence theorem
({prf:ref}`thm-dominated-convergence`).
:::

(sec-smb-theorem)=
## The theorem

The information of the first $n$ observations, divided by $n$, converges at almost every point if a single observation has finite entropy.
If $T$ is not ergodic, then the limit need not be constant, but its integral is always the entropy.

:::{prf:theorem} Convergence of the mean information
:label: thm-convergence-of-the-mean-information

Let $\xi$ be a countable partition of $X$ with $H_\mu(\xi)<\infty$, and let $\mathcal{G}$ be the $\sigma$-algebra that is generated by the
sets $T^{-k}(A)$ with $k\geq1$ and $A\in\sigma(\xi)$. For $n\to\infty$

$$
-\frac1n\log\mu(\xi^T_n[x])\to\mathbb{E}\big(I_\mu(\xi\mid\mathcal{G})\bigm|\mathcal{I}_T\big)(x)
$$

for almost every $x\in X$ and in $L^1(\mu)$. The integral of the limit is $h_\mu(T,\xi)$. If $T$ is ergodic for $\mu$, then the limit is
$h_\mu(T,\xi)$ almost everywhere.
:::

:::{prf:proof}
Let $\mathcal{G}_j$ and $g_j$ be as in {prf:ref}`lem-information-of-iterated-partitions`. The $\sigma$-algebras $\mathcal{G}_j$ increase and
generate $\mathcal{G}$. Let $f=I_\mu(\xi\mid\mathcal{G})$. By {prf:ref}`thm-convergence-of-information-functions` and
{prf:ref}`cor-convergence-of-information-functions-in-the-mean` the functions $g_j$ converge to $f$ almost everywhere and in $L^1(\mu)$, and
by {prf:ref}`lem-maximal-inequality-for-the-information` the function $\sup_jg_j$ is integrable. We replace $f$ and all $g_j$ by $0$ on the
null set on which this supremum or $f$ is infinite. Since $T$ preserves $\mu$, this changes the values $g_j(T^k(x))$ for $j,k\in\mathbb{N}$
only for the points $x$ of a null set. {prf:ref}`lem-information-of-iterated-partitions` gives

$$
-\frac1n\log\mu(\xi^T_n[x])=\frac1nI_\mu(\xi^T_n)(x)=\frac1n\sum_{k=0}^{n-1}g_{n-1-k}(T^k(x))
$$

for almost every $x$ and all $n\geq1$. By {prf:ref}`thm-maker-ergodic-theorem` the right-hand side converges to
$\mathbb{E}(f\mid\mathcal{I}_T)(x)$ for almost every $x$, and by {prf:ref}`thm-maker-theorem-in-lebesgue-spaces` for $p=1$ it converges in
$L^1(\mu)$. By {prf:ref}`prop-rules-for-conditional-expectations`(1), {prf:ref}`prop-rules-for-information-functions`(1), and
{prf:ref}`thm-entropy-and-the-future`

$$
\int\mathbb{E}(f\mid\mathcal{I}_T)\,d\mu=\int f\,d\mu=H_\mu(\xi\mid\mathcal{G})=h_\mu(T,\xi) .
$$

If $T$ is ergodic, then the limit is $\int f\,d\mu=h_\mu(T,\xi)$ almost everywhere by {prf:ref}`cor-maker-theorem-for-ergodic-maps`.
:::

For an ergodic map and a finite partition this is the classical theorem.

:::{prf:theorem} Shannon–McMillan–Breiman theorem
:label: thm-shannon-mcmillan-breiman-theorem

Let $T$ be ergodic for $\mu$, and let $\xi$ be a finite partition of $X$. Then

$$
-\frac1n\log\mu(\xi^T_n[x])\to h_\mu(T,\xi)\qquad\text{for }n\to\infty
$$

for almost every $x\in X$ and in $L^1(\mu)$.
:::

:::{prf:proof}
Finite partitions have finite entropy ({prf:ref}`thm-largest-entropy-of-a-partition`). So this is a case of
{prf:ref}`thm-convergence-of-the-mean-information`.
:::

By {prf:ref}`thm-convergence-of-the-mean-information` the statement also holds for every countable partition $\xi$ with $H_\mu(\xi)<\infty$.
If $\xi$ is in addition a generator of $T$, then the limit is the entropy $h_\mu(T)$ of the map ({prf:ref}`thm-kolmogorov-sinai-theorem` and
{prf:ref}`thm-kolmogorov-sinai-theorem-for-invertible-maps`). For example, let $S$ be a countable set, and let $m$ be a probability measure
on $S^{\mathbb{N}}$ for which the shift is ergodic and for which the letter $x_0$ has finite entropy. Then for almost every sequence $x$ the
measure of the set of the sequences that begin with $x_0x_1\cdots x_{n-1}$ is $e^{-n(h+o(1))}$ with $h=h_m(\sigma)$
({prf:ref}`thm-entropy-of-shift-invariant-measures`).

The theorem has a consequence for the number of the atoms. Most of the measure belongs to atoms whose measure is $e^{-nh}$ up to a factor
$e^{o(n)}$, and so there are $e^{nh}$ of these atoms, up to a factor of the same kind.

:::{prf:corollary} Asymptotic equipartition
:label: cor-asymptotic-equipartition

Let $T$ be ergodic for $\mu$, let $\xi$ be a countable partition of $X$ with $H_\mu(\xi)<\infty$, and let $h=h_\mu(T,\xi)$.

1. For almost every $x\in X$ and every $\varepsilon>0$ there is $n_0$ such that

   $$
   e^{-n(h+\varepsilon)}\leq\mu(\xi^T_n[x])\leq e^{-n(h-\varepsilon)}\qquad\text{for all }n\geq n_0 .
   $$

1. Let $0<\delta<1$, and let $N_n(\delta)$ be the smallest number of atoms of $\xi^T_n$ whose union has at least the measure $1-\delta$.
   Then $\frac1n\log N_n(\delta)\to h$ for $n\to\infty$.
:::

:::{prf:proof}
(1) This is the convergence almost everywhere in {prf:ref}`thm-convergence-of-the-mean-information`.

(2) Since the atoms of $\xi^T_n$ are countably many sets with the total measure $1$, and $\delta>0$, the number $N_n(\delta)$ is finite. Let
$\varepsilon>0$, and let $E_n$ be the set of the points $x$ with $e^{-n(h+\varepsilon)}\leq\mu(\xi^T_n[x])\leq e^{-n(h-\varepsilon)}$. This
set is a union of atoms of $\xi^T_n$. By (1) almost every $x$ belongs to $E_n$ for all large $n$, and so $\mu(E_n)\to1$
({prf:ref}`thm-dominated-convergence` for the indicator functions). Each atom in $E_n$ has at least the measure $e^{-n(h+\varepsilon)}$. So
there are at most $e^{n(h+\varepsilon)}$ of them, and $N_n(\delta)\leq e^{n(h+\varepsilon)}$ if $\mu(E_n)\geq1-\delta$.

Let $U$ be a union of $N_n(\delta)$ atoms with $\mu(U)\geq1-\delta$. If $n$ is so large that $\mu(E_n)\geq1-\frac{1-\delta}2$, then
$\mu(U\cap E_n)\geq\frac{1-\delta}2$. The set $U\cap E_n$ is the union of at most $N_n(\delta)$ atoms, and each of them has at most the
measure $e^{-n(h-\varepsilon)}$. So $N_n(\delta)\geq\frac{1-\delta}2e^{n(h-\varepsilon)}$. Hence all limit points of the sequence
$\frac1n\log N_n(\delta)$ lie between $h-\varepsilon$ and $h+\varepsilon$, for every $\varepsilon>0$.
:::

In (2) the limit does not depend on $\delta$. For the coin at the beginning of this page and any $\delta$ about $e^{0.562n}$ of the
$2^n\approx e^{0.693n}$ sequences are enough to carry the probability $1-\delta$.

(sec-smb-examples)=
## Examples

For Bernoulli shifts the theorem is the strong law of large numbers, and for the Parry measure the convergence is uniform. The last two
examples concern maps that are not ergodic and partitions of infinite entropy.

:::{prf:example} Mean information
:label: ex-mean-information

For a probability measure $m$ on a space $S^{\mathbb{N}}$ of sequences in a countable set $S$ let $m(w)$ be the measure of the set of the
sequences that begin with the word $w$.

1. Let $\nu$ be a probability measure on $S$, let $p_a=\nu(\{a\})$, and let $m=\nu^{\mathbb{N}}$. Then $-\frac1n\log m(x_0\cdots x_{n-1})$
   is the mean value of the numbers $-\log p_{x_k}$ with $0\leq k<n$. If $-\sum_ap_a\log p_a<\infty$, then the convergence of these mean
   values to $-\sum_ap_a\log p_a$ almost everywhere and in $L^1(m)$ is the strong law of large numbers.
1. Let $T$ be an irreducible matrix with entries in $\{0,1\}$ and with rows and columns indexed by a finite nonempty set, and let $m$ be its
   one-sided Parry measure. Then $-\frac1n\log m(x_0\cdots x_{n-1})\to\log r(T)$ uniformly on $X_T^+$.
1. Let $S=\{0,1\}$, let $\nu$ be the measure with $\nu(\{0\})=\nu(\{1\})=\frac12$, let $o$ be the sequence of zeros, and let
   $m=\frac12\nu^{\mathbb{N}}+\frac12\delta_o$. The shift preserves $m$, and it is not ergodic for $m$. The numbers
   $-\frac1n\log m(x_0\cdots x_{n-1})$ converge to $\log2$ for every $x\neq o$ and to $0$ for $x=o$. The mean value $\frac12\log2$ of the
   limit is $h_m(\sigma)$.
1. For the identity map of $X$ and a countable partition $\xi$ the numbers $-\frac1n\log\mu(\xi^T_n[x])$ with $n\geq1$ are
   $\frac1nI_\mu(\xi)(x)$. They converge to $0$ for almost every $x$. If $H_\mu(\xi)=\infty$, then they do not converge in $L^1(\mu)$, and
   $h_\mu(\mathrm{id},\xi)=\infty$ is not the mean value of the limit. So the condition $H_\mu(\xi)<\infty$ in
   {prf:ref}`thm-convergence-of-the-mean-information` cannot be omitted.
:::

:::{prf:proof}
(1) We have $m(x_0\cdots x_{n-1})=p_{x_0}\cdots p_{x_{n-1}}$, and the letters $x_k$ are independent with the distribution $\nu$
({prf:ref}`thm-independent-variables-and-products`(2)). The function $a\mapsto-\log p_a$ has the integral $-\sum_ap_a\log p_a$ for $\nu$. So
the claim is {prf:ref}`thm-strong-law-of-large-numbers`.

(2) For $x\in X_T^+$ and $\lambda=r(T)$ {prf:ref}`prop-cylinders-of-the-parry-measure` gives
$-\log m(x_0\cdots x_{n-1})=(n-1)\log\lambda-\log(u_{x_0}v_{x_{n-1}})$. The last term is bounded.

(3) Both $\nu^{\mathbb{N}}$ and $\delta_o$ are invariant under the shift, and so $m$ is invariant. The set $\{o\}$ has the measure $\frac12$
for $m$, and $\sigma^{-1}(\{o\})$ differs from it only by the sequence $(1,0,0,\dots)$, which has the measure $0$. Hence $\sigma$ is not
ergodic. For $x\neq o$ and all large $n$ the word $x_0\cdots x_{n-1}$ contains the letter $1$, and $m(x_0\cdots x_{n-1})=\frac122^{-n}$. For
$x=o$ it is $\frac122^{-n}+\frac12$. This gives the limits. By {prf:ref}`thm-convergence-of-the-mean-information` for the partition
$x\mapsto x_0$ and by {prf:ref}`thm-entropy-of-shift-invariant-measures` the integral of the limit is $h_m(\sigma)$.

(4) Here $\xi^T_n[x]=\xi[x]$ for $n\geq1$. The function $I_\mu(\xi)$ is finite almost everywhere and has the integral $H_\mu(\xi)$
({prf:ref}`prop-rules-for-information-functions`(1)), and $h_\mu(\mathrm{id},\xi)=\inf_{n\geq1}\frac1nH_\mu(\xi)$.
:::

% history

In 1948 Shannon considered sources that are described by an ergodic Markov process with finitely many states. For large $N$ the sequences of
$N$ letters of such a source fall into two classes, one with a small total probability and one in which $-\frac1N\log p$ is as close to the
entropy as one likes for the probability $p$ of each sequence (Theorem 3, p. 397 of {cite}`Shannon1948`). This is convergence in
probability, as McMillan remarks (Sections 7.1 and 7.2, p. 208 of {cite}`McMillan1953`). The next theorem of Shannon's paper is the second
part of {prf:ref}`cor-asymptotic-equipartition` for these sources (Theorem 4, p. 397 of {cite}`Shannon1948`).

McMillan proved in 1953 the convergence in $L^1$ for all stationary sources over a finite alphabet, with the entropy as the limit in the
ergodic case (Section 9.1, p. 212 of {cite}`McMillan1953`). The name asymptotic equipartition property is from the same paper (Section 7.1,
p. 208 of {cite}`McMillan1953`). Breiman proved in 1957 that for stationary ergodic processes with finitely many values the convergence
holds almost surely (Theorem 2, p. 810 of {cite}`Breiman1957`). The proof uses an ergodic theorem for the averages of the functions
$g_k\circ T^k$, where the functions $g_k$ converge and have an integrable supremum (Theorem 1, p. 810 of {cite}`Breiman1957`); compare
{prf:ref}`thm-maker-ergodic-theorem`. In a correction of 1960 Breiman replaced the argument by which the functions $g_k$ of the information
have these two properties; the new one estimates the measure of the set on which the supremum is large (pp. 809–810 of
{cite}`Breiman1960Correction`).

For stationary processes whose single variables have countably many values and finite entropy, Carleson proved the convergence in the mean
in 1958 (§ 2, pp. 175–177 of {cite}`Carleson1958`). Chung proved in 1961 that the supremum is integrable in this case too, and deduced from
it the convergence in the mean and almost everywhere (Theorem, p. 613 of {cite}`Chung1961`); compare
{prf:ref}`lem-maximal-inequality-for-the-information`.

Walters's book states the theorem for ergodic maps and finite partitions, with the consequence for the numbers of atoms (pp. 93–94 of
{cite}`Walters1982`). The survey of Cornfeld and Sinai states the convergence almost everywhere, for ergodic automorphisms of Lebesgue
spaces and finite partitions (Theorem 3.1, p. 41 of {cite}`CornfeldSinai1989Entropy`). For ergodic actions of infinite amenable groups and
finite partitions the book of Kerr and Li proves the convergence almost everywhere along suitable Følner sequences, which take the place of
the sets $\{0,\dots,n-1\}$, and it reports on the earlier work on this subject (Section 9.8, p. 208, and pp. 228–229 of {cite}`KerrLi2016`).

% formalisation-note

The formalisation links on this page point to Tau Ceti (by the Tau Ceti contributors). The theorem for finite partitions is in
`TauCeti/Dynamics/Ergodic/MeasureEntropy/ShannonMcMillanBreiman.lean`, with convergence almost everywhere and in $L^1$. The limit for maps
that need not be ergodic is called `informationRate` there. The formula for the information of an iterated partition is in
`Information.lean` in the same directory. The information function given a $\sigma$-algebra is `condInformation` in the directory
`TauCeti/InformationTheory/CondExpPartitionEntropy`, which also contains the integrability of the supremum, for countable partitions with a
larger constant than here, and the convergence along increasing $\sigma$-algebras, almost everywhere for countable partitions and in $L^1$
for finite ones. The proof of the theorem there has the same steps as the one on this page; the ergodic theorem for sequences of functions
is in `TauCeti/Probability/Ergodic/Maker.lean`. The convergence for countable partitions of finite entropy and the number of the atoms in
{prf:ref}`cor-asymptotic-equipartition`(2) are not formalised in these files.
