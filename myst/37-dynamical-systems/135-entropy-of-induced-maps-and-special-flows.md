(sec-entropy-of-induced-maps-and-special-flows)=
# Entropy of induced maps and of special flows

For a measure-preserving transformation, Abramov's formulas compute the entropy of the map that it induces on a set, and the entropy of the
flow built under a function, from the entropy of the transformation and from the mean of the return time or of the function. For example,
let a fair coin be tossed again and again, and let the shift move the sequence of the results by one place. Its entropy is $\log2$ per toss.
If one looks only at the times at which the coin shows heads, then two tosses are made on average from one observation to the next, and the
entropy per observation is $2\log2$. If instead a point has to wait for the time $c$ before each shift, then one obtains a flow, and its
entropy per unit of time is $\frac1c\log2$. In both cases the entropy that is produced in a long time is the same as before, and only the
clock is another one.

This page contains, as its main results, Abramov's formula for the entropy of the map that is induced on a set visited by almost every
orbit, for maps that preserve a probability measure and need be neither ergodic nor bijective ({prf:ref}`thm-entropy-of-induced-maps`); the
theorem that the time maps $\varphi_t$ of a measurable flow have the entropies $|t|\,h(\varphi)$, where $h(\varphi)$ is the entropy of
$\varphi_1$ ({prf:ref}`thm-entropy-of-time-maps-of-measurable-flows`); and Abramov's formula for the entropy of the special flow over an
automorphism under an integrable function ({prf:ref}`thm-entropy-of-special-flows`).

It also contains three lemmas on the entropy of maps, on partitions that are determined by the observations of another partition
({prf:ref}`lem-entropy-of-determined-partitions`), on functions with positive integers as values
({prf:ref}`lem-entropy-of-integer-valued-functions`), and on increasing sequences of invariant sets
({prf:ref}`lem-entropy-on-increasing-invariant-sets`); the comparison of the entropies with respect to a partition of a subset
({prf:ref}`lem-entropy-of-partitions-under-induced-maps`); the entropy of Kakutani towers ({prf:ref}`cor-entropy-of-kakutani-towers`); the
relation between the entropies of Kakutani equivalent maps, which shows that entropy zero is preserved
({prf:ref}`cor-entropy-zero-and-kakutani-equivalence`); the definition of the entropy of a measurable flow
({prf:ref}`def-entropy-of-a-measurable-flow`) and its behaviour under factors, isomorphisms, and products
({prf:ref}`prop-rules-for-the-entropy-of-a-measurable-flow`); the entropy of skew products with rotations of a circle in the fibres
({prf:ref}`prop-entropy-of-circle-extensions`); the entropies of all invariant probability measures of a special flow under a function with
a positive lower bound ({prf:ref}`cor-invariant-measures-of-special-flows-and-entropy`); the entropy of skew products with a flow in the
fibres ({prf:ref}`cor-entropy-of-skew-products-with-a-flow`); the entropy of time changes ({prf:ref}`cor-entropy-and-time-changes`); and
examples ({prf:ref}`ex-entropy-of-induced-maps` and {prf:ref}`ex-entropy-of-special-flows`).

**Conventions.** The conventions are those of [](#sec-entropy-of-partitions), [](#sec-kolmogorov-sinai-entropy), and
[](#sec-special-flows-and-time-changes). In particular $(X,\mathcal{A},\mu)$ is a probability space, and $T\colon X\to X$ is a measurable
map that preserves $\mu$. It need not be bijective. Countable partitions are identified with measurable maps to a countable set,
$\xi\leq\eta$ means that $\eta$ refines $\xi$, and $\xi^T_n$ is the partition $x\mapsto(\xi(x),\xi(T(x)),\dots,\xi(T^{n-1}(x)))$. A
*measurable automorphism* is a bijective measurable map with a measurable inverse, and a set is conull if its complement is a null set. The
return time $\tau_A$ and the induced map $T_A\colon X\to X$ are those of {prf:ref}`def-return-time-and-induced-map`. For $A\in\mathcal{A}$
with $\mu(A)>0$ let

$$
\overline\mu_A=\mu(A)^{-1}\mu_A
$$

be the probability measure on $A$ that is given by $\overline\mu_A(B)=\mu(B)/\mu(A)$. The map $T_A$ takes $A$ into itself, and its
restriction to $A$ preserves $\overline\mu_A$ ({prf:ref}`cor-induced-maps-for-finite-measures`). The entropy of this restriction is written
$h_{\overline\mu_A}(T_A)$. The orbit of $x$ *visits* $A$ if there is $n\in\mathbb{N}=\{0,1,2,\dots\}$ with $T^n(x)\in A$. The letters
$\varphi$ and $\psi$ stand for flows. The function that is written $\varphi$ in {prf:ref}`lem-entropy-function` is written $\ell$ here, that
is, $\ell(t)=-t\log t$ for $t>0$ and $\ell(0)=0$. Logarithms are natural logarithms, and $0\cdot\infty=0$.

(sec-ei-lemmas)=
## Three lemmas

If the observations of one partition at the times $0,1,2,\dots$ determine another one, then they produce at least as much entropy.

:::{prf:lemma} Partitions determined by observations
:label: lem-entropy-of-determined-partitions

Let $\xi$ and $\eta$ be countable partitions of $X$ with $H_\mu(\xi)<\infty$. If every atom of $\xi$ is equal almost everywhere to a set in
the $\sigma$-algebra $\mathcal{S}^+_T(\eta)$, which is generated by the sets $T^{-k}(B)$ with $k\in\mathbb{N}$ and $B\in\sigma(\eta)$, then
$h_\mu(T,\xi)\leq h_\mu(T,\eta)$.
:::

:::{prf:proof}
Let $n\geq1$. By {prf:ref}`thm-entropy-and-conditional-entropy` and {prf:ref}`prop-rules-for-the-entropy-of-a-partition`(5) we have

$$
h_\mu(T,\xi)\leq h_\mu(T,\eta^T_n)+H_\mu(\xi\mid\eta^T_n)=h_\mu(T,\eta)+H_\mu(\xi\mid\sigma(\eta^T_n)) .
$$

The $\sigma$-algebras $\sigma(\eta^T_n)$ increase with $n$, and their union generates $\mathcal{S}^+_T(\eta)$. So
{prf:ref}`thm-conditional-entropy-along-increasing-sigma-algebras` shows that the last term converges to
$H_\mu(\xi\mid\mathcal{S}^+_T(\eta))$ as $n\to\infty$. This number is $0$: if $A$ is an atom of $\xi$, then
$\mu(A\mid\mathcal{S}^+_T(\eta))=1_A$ almost everywhere, because $A$ is equal almost everywhere to a set in $\mathcal{S}^+_T(\eta)$, and
$\ell(0)=\ell(1)=0$.
:::

:::{prf:lemma} Entropy of an integer-valued function
:label: lem-entropy-of-integer-valued-functions

Let $n\colon X\to\{1,2,\dots\}$ be a measurable function. As a countable partition it has the entropy

$$
H_\mu(n)\leq\log2\int n\,d\mu .
$$

If the integral is finite, there is equality if and only if $\mu(\{n=k\})=2^{-k}$ for every $k\geq1$.
:::

:::{prf:proof}
We may suppose that the integral is finite. Let $p_k=\mu(\{n=k\})$ and $q_k=2^{-k}$ for $k\geq1$. Then $\sum_kp_k=\sum_kq_k=1$ and $\int
n\,d\mu=\sum_kkp_k$. By {prf:ref}`lem-entropy-function`(4) we have

$$
\ell(p_k)\leq\ell(q_k)-(1+\log q_k)(p_k-q_k)=-p_k\log q_k+q_k-p_k=kp_k\log2+q_k-p_k ,
$$

with equality only for $p_k=q_k$. The sum over $k$ gives the claims.
:::

:::{prf:lemma} Increasing invariant sets
:label: lem-entropy-on-increasing-invariant-sets

Let $X_1\subseteq X_2\subseteq\cdots$ be sets in $\mathcal{A}$ with $T^{-1}(X_k)=X_k$ for every $k$, with $\mu(X_1)>0$, and with
$\mu\big(\bigcup_kX_k\big)=1$. Let $\mu_k(B)=\mu(B\cap X_k)/\mu(X_k)$ for $B\in\mathcal{A}$. The probability measures $\mu_k$ are invariant
under $T$, and

$$
h_\mu(T)=\lim_{k\to\infty}\mu(X_k)\,h_{\mu_k}(T) .
$$
:::

:::{prf:proof}
We have $T^{-1}(B)\cap X_k=T^{-1}(B\cap X_k)$ for $B\in\mathcal{A}$, and so $\mu_k$ is invariant. Let $p_k=\mu(X_k)$. If $p_k<1$, let
$\mu'_k$ be the invariant probability measure $B\mapsto\mu(B\setminus X_k)/(1-p_k)$, and if $p_k=1$, let $\mu'_k=\mu$. In both cases
$\mu=p_k\mu_k+(1-p_k)\mu'_k$. By {prf:ref}`thm-entropy-is-affine-in-the-measure`(2) we have $p_kh_{\mu_k}(T)\leq h_\mu(T)$ for every $k$.
Conversely, let $\xi$ be a finite partition of $X$ with $N$ atoms. By {prf:ref}`thm-entropy-is-affine-in-the-measure`(1),
{prf:ref}`prop-rules-for-the-entropy-of-a-partition`(1), and {prf:ref}`thm-largest-entropy-of-a-partition`,

$$
h_\mu(T,\xi)=p_kh_{\mu_k}(T,\xi)+(1-p_k)h_{\mu'_k}(T,\xi)\leq p_kh_{\mu_k}(T)+(1-p_k)\log N .
$$

Since $p_k\to1$, we obtain $h_\mu(T,\xi)\leq\liminf_kp_kh_{\mu_k}(T)$. By {prf:ref}`thm-entropy-by-finite-partitions` the supremum of the
left side over $\xi$ is $h_\mu(T)$.
:::

(sec-ei-induced-maps)=
## Induced maps

Suppose that almost every orbit of $T$ visits the set $A\in\mathcal{A}$. In other words, the union of the sets $T^{-n}(A)$ with $n\geq0$ is
conull. By Kac's formula ({prf:ref}`thm-kac-formula`) this means that $\int_A\tau_A\,d\mu=1$. So $\mu(A)>0$, and the mean return time is

$$
\int\tau_A\,d\overline\mu_A=\frac1{\mu(A)} .
$$ (eq-mean-return-time)

One step of the induced map $T_A$ corresponds on average to $1/\mu(A)$ steps of $T$, and one expects that it produces $1/\mu(A)$ times the
entropy. For the proof we first compare the partitions of $A$ with partitions of $X$. If $T$ is bijective, then the past of a point can be
used: the partition of $A$ has to record how long ago the last visit to $A$ took place.

:::{prf:lemma} Partitions of a subset
:label: lem-entropy-of-partitions-under-induced-maps

Let $T$ be a measurable automorphism, and let $A\in\mathcal{A}$ be a set such that for every $x\in X$ we have $T^n(x)\in A$ for infinitely
many $n>0$ and for infinitely many $n<0$. For $x\in A$ let

$$
\beta(x)=\min\{n\geq1:T^{-n}(x)\in A\} .
$$

Then $\mu(A)>0$ and $\beta\circ T_A=\tau_A$ on $A$. Let $\eta$ be a countable partition of $A$ with $H_{\overline\mu_A}(\eta)<\infty$ that
refines the partition $\beta$, and let $\widehat\eta$ be the partition of $X$ whose atoms are the atoms of $\eta$ and the set $X\setminus
A$. Then $H_\mu(\widehat\eta)<\infty$, and

$$
h_\mu(T,\widehat\eta)=\mu(A)\,h_{\overline\mu_A}(T_A,\eta) .
$$
:::

:::{prf:proof}
By {prf:ref}`thm-kac-formula` we have $\int_A\tau_A\,d\mu=1$, and so $\mu(A)>0$. Let $R\colon A\to A$ be the restriction of $T_A$. Let $x\in
A$, let $n=\tau_A(x)$, and let $y=R(x)=T^n(x)$. For $0<m<n$ the point $T^{-m}(y)=T^{n-m}(x)$ is not in $A$, and $T^{-n}(y)=x$ is in $A$. So
$\beta(R(x))=\tau_A(x)$.

*The entropy of $\widehat\eta$.* Let $(B_i)_{i\in I}$ be the atoms of $\eta$. By {prf:ref}`lem-entropy-function`(2) we have

$$
\begin{aligned}
H_\mu(\widehat\eta)&=\ell(1-\mu(A))+\sum_i\ell\big(\mu(A)\,\overline\mu_A(B_i)\big)\\
&=\ell(1-\mu(A))+\ell(\mu(A))+\mu(A)\,H_{\overline\mu_A}(\eta)<\infty .
\end{aligned}
$$

*The futures of the two partitions.* Let $\mathcal{G}$ be the $\sigma$-algebra on $X$ that is generated by the sets $T^{-k}(B)$ with
$k\geq1$ and $B\in\sigma(\widehat\eta)$, and let $\mathcal{H}$ be the $\sigma$-algebra on $A$ that is generated by the sets $R^{-k}(B)$ with
$k\geq1$ and $B\in\sigma(\eta)$. By {prf:ref}`thm-entropy-and-the-future`, applied to $T$ and to $R$, we have to show that

$$
H_\mu(\widehat\eta\mid\mathcal{G})=\mu(A)\,H_{\overline\mu_A}(\eta\mid\mathcal{H}) .
$$ (eq-entropies-given-the-futures)

*(a) We have $A\in\mathcal{G}$.* The sets $\{\tau_A>k\}=\bigcap_{1\leq i\leq k}T^{-i}(X\setminus A)$ with $k\in\mathbb{N}$ belong to
$\mathcal{G}$, and so $\tau_A\colon X\to\{1,2,\dots\}$ is $\mathcal{G}$-measurable. Let $x\in X$, let $n=\tau_A(x)$, and let $z=T^n(x)\in
A$. For $0<m<n$ the point $T^{-m}(z)=T^{n-m}(x)$ is not in $A$. So $\beta(z)\geq n$, and $\beta(z)=n$ if and only if $x\in A$. Therefore

$$
A=\bigcup_{n\geq1}\{\tau_A=n\}\cap T^{-n}\big(\{y\in A:\beta(y)=n\}\big) .
$$

The sets $\{y\in A:\beta(y)=n\}$ belong to $\sigma(\eta)\subseteq\sigma(\widehat\eta)$, because $\eta$ refines $\beta$. So
$A\in\mathcal{G}$.

*(b) We have $\mathcal{H}=\{G\cap A:G\in\mathcal{G}\}$.* For $x\in A$ and $j\geq1$ let $s_j(x)$ be the $j$th one of the integers $n\geq1$
with $T^n(x)\in A$. By {prf:ref}`lem-visits-and-the-induced-map` we have $R^j(x)=T^{s_j(x)}(x)$, and

$$
s_j(x)=\sum_{i=0}^{j-1}\tau_A(R^i(x))=\sum_{i=1}^j\beta(R^i(x)) .
$$

The right side of (b) is a $\sigma$-algebra on $A$. Whether $s_j(x)=k$ holds for a point $x\in A$ depends only on which of the points
$T(x),\dots,T^k(x)$ lie in $A$, and so $\{x\in A:s_j(x)=k\}$ has the form $G\cap A$ with $G\in\mathcal{G}$. For $j\geq1$ and
$B\in\sigma(\eta)$ we have

$$
R^{-j}(B)=\bigcup_{k\geq1}\{x\in A:s_j(x)=k\}\cap T^{-k}(B) ,
$$

and so these generators of $\mathcal{H}$ belong to the right side of (b). Conversely, the $\sigma$-algebra on the right side is generated by
the sets $A\cap T^{-k}(B)$ with $k\geq1$ and $B\in\sigma(\widehat\eta)$ ({prf:ref}`prop-measurable-maps`(3), for the inclusion of $A$ into
$X$). Since $\beta$ is $\sigma(\eta)$-measurable, the functions $\beta\circ R^i$ with $i\geq1$ are $\mathcal{H}$-measurable, and by the last
formula for $s_j$ so are the functions $s_j$. For $B\subseteq A$ in $\sigma(\eta)$ we have

$$
\begin{aligned}
A\cap T^{-k}(B)&=\bigcup_{j=1}^k\{x\in A:s_j(x)=k\}\cap R^{-j}(B)\in\mathcal{H},\\
A\cap T^{-k}(X\setminus A)&=A\setminus\bigcup_{j=1}^k\{x\in A:s_j(x)=k\}\in\mathcal{H} .
\end{aligned}
$$

Every set in $\sigma(\widehat\eta)$ is a set in $\sigma(\eta)$ or the union of such a set and of $X\setminus A$. So (b) holds.

*(c) The conditional probabilities.* Let $B\in\mathcal{A}$ with $B\subseteq A$, let $g$ be an $\mathcal{H}$-measurable version of
$\overline\mu_A(B\mid\mathcal{H})$, and let $\widetilde g$ be equal to $g$ on $A$ and to $0$ on $X\setminus A$. By (b) and (a) the sets in
$\mathcal{H}$ belong to $\mathcal{G}$, and so $\widetilde g$ is $\mathcal{G}$-measurable. For $G\in\mathcal{G}$ we have $G\cap
A\in\mathcal{H}$ and

$$
\int_G\widetilde g\,d\mu=\mu(A)\int_{G\cap A}g\,d\overline\mu_A=\mu(A)\,\overline\mu_A(B\cap G)=\mu(B\cap G) .
$$

So $\mu(B\mid\mathcal{G})$ is equal to $\overline\mu_A(B\mid\mathcal{H})$ almost everywhere on $A$ and to $0$ almost everywhere on
$X\setminus A$. By (a) we also have $\mu(X\setminus A\mid\mathcal{G})=1_{X\setminus A}$ almost everywhere. Since $\ell(0)=\ell(1)=0$, it
follows that

$$
H_\mu(\widehat\eta\mid\mathcal{G})=\int_A\sum_i\ell\big(\overline\mu_A(B_i\mid\mathcal{H})\big)\,d\mu
=\mu(A)\,H_{\overline\mu_A}(\eta\mid\mathcal{H}) ,
$$

and this is {eq}`eq-entropies-given-the-futures`.
:::

:::{prf:theorem} Abramov's formula for induced maps
:label: thm-entropy-of-induced-maps

Let $A\in\mathcal{A}$ be a set such that for almost every $x\in X$ there is $n\in\mathbb{N}$ with $T^n(x)\in A$. Then $\mu(A)>0$, and

$$
h_\mu(T)=\mu(A)\,h_{\overline\mu_A}(T_A) .
$$

In particular this holds if $T$ is ergodic and $\mu(A)>0$, and also if $T$ is a measurable automorphism and for almost every $x\in X$ there
is $n\in\mathbb{Z}$ with $T^n(x)\in A$.
:::

:::{prf:proof}
The two special cases satisfy the hypothesis by {prf:ref}`thm-orbits-of-ergodic-maps` and by
{prf:ref}`cor-visits-in-both-directions-for-finite-measures`. By {prf:ref}`thm-kac-formula` we have $\int_A\tau_A\,d\mu=1$, and so
$\mu(A)>0$ and $\int\tau_A\,d\overline\mu_A=1/\mu(A)$.

*Step 1: measurable automorphisms.* Let $T$ be a measurable automorphism. Let $A_1$ be the set of the $x\in A$ with $T^n(x)\in A$ for
infinitely many $n>0$ and for infinitely many $n<0$. By {prf:ref}`prop-special-flows-over-induced-maps`, applied to $T$ and to the constant
function $1$, the set $A_1$ is measurable, $A\setminus A_1$ is a null set, and $T_A$ restricts to a measurable automorphism of $A_1$. Let
$X_1=\bigcup_{n\in\mathbb{Z}}T^{-n}(A_1)$. Then $T(X_1)=X_1$, and $X_1$ is conull, because almost every orbit visits $A$ and
$\bigcup_nT^{-n}(A\setminus A_1)$ is a null set. We have $X_1\cap A=A_1$, and every $x\in X_1$ satisfies $T^n(x)\in A_1$ for infinitely many
$n>0$ and for infinitely many $n<0$. For $x\in A_1$ the return times to $A$ and to $A_1$ are equal, because the orbit of $x$ lies in $X_1$.
By {prf:ref}`prop-restriction-to-a-conull-invariant-set` and {prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant` the two entropies in
the claim do not change if $X$ is replaced by $X_1$ and $A$ by $A_1$. So we may suppose that $T$ and $A$ satisfy the hypotheses of
{prf:ref}`lem-entropy-of-partitions-under-induced-maps`, and we use its notation. Since $T_A$ preserves $\overline\mu_A$, we have

$$
\int\beta\,d\overline\mu_A=\int\beta\circ T_A\,d\overline\mu_A=\int\tau_A\,d\overline\mu_A=\frac1{\mu(A)}<\infty ,
$$

and so $H_{\overline\mu_A}(\beta)<\infty$ by {prf:ref}`lem-entropy-of-integer-valued-functions`. Let $\mathcal{E}$ be the set of the
countable partitions $\eta$ of $A$ that refine $\beta$ and satisfy $H_{\overline\mu_A}(\eta)<\infty$. By
{prf:ref}`lem-entropy-of-partitions-under-induced-maps` it suffices to show that

$$
\sup_{\eta\in\mathcal{E}}h_{\overline\mu_A}(T_A,\eta)=h_{\overline\mu_A}(T_A)\qquad\text{and}\qquad
\sup_{\eta\in\mathcal{E}}h_\mu(T,\widehat\eta)=h_\mu(T) .
$$

In both equations the left side is at most the right side. If $\zeta$ is a countable partition of $A$ of finite entropy, then
$\zeta\vee\beta\in\mathcal{E}$ by {prf:ref}`cor-subadditivity-of-entropy`, and $h_{\overline\mu_A}(T_A,\zeta)\leq
h_{\overline\mu_A}(T_A,\zeta\vee\beta)$ by {prf:ref}`prop-rules-for-the-entropy-of-a-partition`(2). This proves the first equation. For the
second one let $\xi$ be a finite partition of $X$ with $N$ atoms, and for $x\in A$ let

$$
\eta(x)=\big(\xi(x),\xi(T^{-1}(x)),\dots,\xi(T^{-(\beta(x)-1)}(x))\big) .
$$

This is a countable partition of $A$ into the sets with the same word $\eta(x)$. Since $\beta(x)$ is the length of the word, $\eta$ refines
$\beta$. On the set $\{\beta=k\}$ the partition $\eta$ has at most $N^k$ non-empty atoms. So by {prf:ref}`thm-chain-rule-for-entropy`,
{prf:ref}`thm-conditional-entropy-given-a-partition`, and {prf:ref}`thm-largest-entropy-of-a-partition`

$$
\begin{aligned}
H_{\overline\mu_A}(\eta)&=H_{\overline\mu_A}(\beta)+H_{\overline\mu_A}(\eta\mid\beta)
\leq H_{\overline\mu_A}(\beta)+\sum_{k\geq1}\overline\mu_A(\{\beta=k\})\,k\log N\\
&=H_{\overline\mu_A}(\beta)+\log N\int\beta\,d\overline\mu_A<\infty ,
\end{aligned}
$$

and $\eta\in\mathcal{E}$. For $x\in X$ let $r(x)=\min\{r\in\mathbb{N}:T^r(x)\in A\}$ and $z=T^{r(x)}(x)$. For $1\leq i\leq r(x)$ the point
$T^{-i}(z)=T^{r(x)-i}(x)$ is not in $A$. So $\beta(z)>r(x)$, and $\xi(x)=\xi(T^{-r(x)}(z))$ is the entry of the word $\eta(z)$ with the
number $r(x)$, if the entries are numbered from $0$ on. Hence every atom of $\xi$ is a countable union of sets of the form $\{x\in
X:r(x)=r\}\cap T^{-r}(B)$ with $r\in\mathbb{N}$ and $B\in\sigma(\widehat\eta)$. The set $\{x\in X:r(x)=r\}$ is the set of the $x$ with
$T^r(x)\in A$ and $T^i(x)\notin A$ for $0\leq i<r$. So the atoms of $\xi$ belong to $\mathcal{S}^+_T(\widehat\eta)$, and $h_\mu(T,\xi)\leq
h_\mu(T,\widehat\eta)$ by {prf:ref}`lem-entropy-of-determined-partitions`. By {prf:ref}`thm-entropy-by-finite-partitions` this proves the
second equation, and with it the theorem for measurable automorphisms.

*Step 2: shifts.* Let $I$ be a countable set, let $J\subseteq I$, let $m$ be a probability measure on $I^{\mathbb{N}}$ that is invariant
under the shift $\sigma$, and let $D=\{z\in I^{\mathbb{N}}:z_0\in J\}$. Suppose that the orbit of $m$-almost every point visits $D$. We
claim that

$$
h_m(\sigma)=m(D)\,h_{\overline m_D}(\sigma_D) .
$$ (eq-induced-shifts)

Let $\hat m$ be the two-sided extension of $m$ on $I^{\mathbb{Z}}$ ({prf:ref}`prop-two-sided-extension-of-an-invariant-measure`, for the
standard Borel space $I$ with the $\sigma$-algebra of all subsets), let $\sigma$ also denote the shift of $I^{\mathbb{Z}}$, and for
$c\in\mathbb{Z}$ let $\rho_c\colon I^{\mathbb{Z}}\to I^{\mathbb{N}}$ be the map with $(\rho_cz)_n=z_{c+n}$. Then
$\rho_0\circ\sigma=\sigma\circ\rho_0$, and $\rho_0$ takes $\hat m$ to $m$. Let $E=\rho_0^{-1}(D)=\{z\in I^{\mathbb{Z}}:z_0\in J\}$. Then
$\sigma^n(z)\in E$ if and only if $\sigma^n(\rho_0(z))\in D$, for $n\in\mathbb{N}$. So the orbit of $\hat m$-almost every point visits $E$,
we have $\tau_E=\tau_D\circ\rho_0$ and $\rho_0\circ\sigma_E=\sigma_D\circ\rho_0$, and $\rho_0$ restricts to a factor map from the
restriction of $\sigma_E$ to $E$ to the restriction of $\sigma_D$ to $D$, for the measures $\overline{\hat m}_E$ and $\overline m_D$. By
{prf:ref}`thm-entropy-of-the-two-sided-extension` and Step 1 we have

$$
h_m(\sigma)=h_{\hat m}(\sigma)=\hat m(E)\,h_{\overline{\hat m}_E}(\sigma_E)=m(D)\,h_{\overline{\hat m}_E}(\sigma_E) ,
$$

and $h_{\overline m_D}(\sigma_D)\leq h_{\overline{\hat m}_E}(\sigma_E)$ by {prf:ref}`thm-measure-entropy-of-factors`(2). We have to prove
the opposite inequality.

As in Step 1 there is a conull measurable set $E_1\subseteq E$ on which $\sigma_E$ restricts to a measurable automorphism $R$, and for the
points $z\in E_1$ there are infinitely many $n>0$ with $\sigma^n(z)\in E$. By {prf:ref}`prop-restriction-to-a-conull-invariant-set` and
{prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant` the maps $\sigma_E$ and $R$ have the same entropy. Let $\mathcal{G}_0$ be the
$\sigma$-algebra of the sets $E_1\cap\rho_0^{-1}(B)$ with measurable $B\subseteq D$, and let $\mathcal{G}_n=\{R^n(C):C\in\mathcal{G}_0\}$
for $n\geq1$. For measurable $B\subseteq D$ the set $R^{-1}(E_1\cap\rho_0^{-1}(B))=E_1\cap\rho_0^{-1}(D\cap\sigma_D^{-1}(B))$ belongs to
$\mathcal{G}_0$. So $\mathcal{G}_0\subseteq\mathcal{G}_1$, and therefore $\mathcal{G}_n\subseteq\mathcal{G}_{n+1}$ for every $n$.

The union of the $\sigma$-algebras $\mathcal{G}_n$ generates the $\sigma$-algebra of $E_1$. The latter is generated by the sets $\{z\in
E_1:z_k=a\}$ with $k\in\mathbb{Z}$ and $a\in I$ ({prf:ref}`prop-measurable-maps`(3), for the inclusion of $E_1$ into $I^{\mathbb{Z}}$). So
we have to see that these sets belong to the union. For $k\geq0$ they belong to $\mathcal{G}_0$. Let $k<0$, let $n\geq-k$, let $z\in E_1$,
and let $u=R^{-n}(z)$. Let $s_n(u)$ be the $n$th one of the integers $j\geq1$ with $\sigma^j(u)\in E$. Then $z=R^n(u)=\sigma^{s_n(u)}(u)$ by
{prf:ref}`lem-visits-and-the-induced-map`, and so $z_k=u_{s_n(u)+k}$. Here $s_n(u)+k\geq n+k\geq0$, and $s_n(u)$ depends only on
$\rho_0(u)$. So the set of the $u\in E_1$ with $u_{s_n(u)+k}=a$ is the union of the sets $\{u\in E_1:s_n(u)=j,\ u_{j+k}=a\}$ with $j\geq n$,
which belong to $\mathcal{G}_0$, and its image $\{z\in E_1:z_k=a\}$ under $R^n$ belongs to $\mathcal{G}_n$.

By {prf:ref}`cor-entropy-along-increasing-sigma-algebras` the entropy of $R$ is the supremum of its entropies with respect to the finite
partitions $\zeta=(C_1,\dots,C_N)$ of $E_1$ whose atoms belong to some $\mathcal{G}_n$. For such a partition the atoms of $R^{-n}\zeta$
belong to $\mathcal{G}_0$. So there are measurable sets $B_i\subseteq D$ with $R^{-n}(C_i)=E_1\cap\rho_0^{-1}(B_i)$. Let
$B'_i=B_i\setminus(B_1\cup\dots\cup B_{i-1})$ for $i<N$ and $B'_N=D\setminus(B_1\cup\dots\cup B_{N-1})$. These sets form a partition
$\vartheta$ of $D$, and we still have $R^{-n}(C_i)=E_1\cap\rho_0^{-1}(B'_i)$, because the sets $R^{-n}(C_i)$ are disjoint with union $E_1$.
So $R^{-n}\zeta$ is the restriction of $\rho_0^{-1}\vartheta$ to $E_1$. By {prf:ref}`prop-rules-for-the-entropy-of-a-partition`(4) the
entropy of $R$ with respect to $\zeta$ is equal to the one with respect to $R^{-n}\zeta$, and by
{prf:ref}`thm-measure-entropy-of-factors`(1) the latter is $h_{\overline m_D}(\sigma_D,\vartheta)\leq h_{\overline m_D}(\sigma_D)$. This
proves {eq}`eq-induced-shifts`.

*Step 3: the general case.* Let $\xi\colon X\to I$ be a finite partition with $A\in\sigma(\xi)$, and let $J\subseteq I$ with
$A=\xi^{-1}(J)$. Let $\Phi(x)=(\xi(T^k(x)))_{k\in\mathbb{N}}$, let $m$ be the image of $\mu$ under $\Phi$, and let $D=\{z\in
I^{\mathbb{N}}:z_0\in J\}$. By {prf:ref}`thm-coding-by-a-partition`(1) the map $\Phi$ is a factor map from $T$ to the shift $\sigma$, for
the measures $\mu$ and $m$. We have $\Phi\circ T=\sigma\circ\Phi$ and $A=\Phi^{-1}(D)$. So $T^n(x)\in A$ if and only if
$\sigma^n(\Phi(x))\in D$. Hence $m(D)=\mu(A)$, the orbit of $m$-almost every point visits $D$, we have $\Phi\circ T_A=\sigma_D\circ\Phi$,
and $\Phi$ restricts to a factor map from the restriction of $T_A$ to $A$ to the restriction of $\sigma_D$ to $D$, for the measures
$\overline\mu_A$ and $\overline m_D$. Let $\zeta_0(z)=z_0$ for $z\in I^{\mathbb{N}}$. Then $\xi=\Phi^{-1}\zeta_0$. By
{prf:ref}`thm-measure-entropy-of-factors` and {eq}`eq-induced-shifts` we obtain

$$
h_\mu(T,\xi)=h_m(\sigma,\zeta_0)\leq h_m(\sigma)=\mu(A)\,h_{\overline m_D}(\sigma_D)\leq\mu(A)\,h_{\overline\mu_A}(T_A) .
$$

Every finite partition of $X$ is refined by a finite partition $\xi$ with $A\in\sigma(\xi)$. So {prf:ref}`thm-entropy-by-finite-partitions`
and {prf:ref}`prop-rules-for-the-entropy-of-a-partition`(2) give $h_\mu(T)\leq\mu(A)\,h_{\overline\mu_A}(T_A)$. Conversely, let $\zeta$ be a
finite partition of $A$, and let $\xi$ be the finite partition of $X$ whose atoms are the atoms of $\zeta$ and the set $X\setminus A$. With
the notation above, $\zeta$ is the preimage under the restriction of $\Phi$ to $A$ of the restriction $\zeta_D$ of $\zeta_0$ to $D$. So by
{prf:ref}`thm-measure-entropy-of-factors` and {eq}`eq-induced-shifts`

$$
\mu(A)\,h_{\overline\mu_A}(T_A,\zeta)=\mu(A)\,h_{\overline m_D}(\sigma_D,\zeta_D)\leq m(D)\,h_{\overline m_D}(\sigma_D)=h_m(\sigma)
\leq h_\mu(T) .
$$

The supremum over $\zeta$ gives $\mu(A)\,h_{\overline\mu_A}(T_A)\leq h_\mu(T)$.
:::

The tower over a map undoes the passage to the induced map, and so its entropy is found by the same formula.

:::{prf:corollary} Entropy of Kakutani towers
:label: cor-entropy-of-kakutani-towers

Let $S\colon Y\to Y$ be a measurable map that preserves a probability measure $\nu$ on $Y$, and let $h\colon Y\to\{1,2,\dots\}$ be a
measurable function with $\int h\,d\nu<\infty$. The entropy of the tower map $S_h$ for its invariant probability measure $\widehat\nu_h$ is

$$
h_{\widehat\nu_h}(S_h)=\frac{h_\nu(S)}{\int h\,d\nu} .
$$
:::

:::{prf:proof}
Let $A=Y\times\{0\}$ be the base of the tower. The orbit of a point $(y,k)$ under $S_h$ visits $A$ at the time $h(y)-k$. We have
$\widehat\nu_h(A)=\big(\int h\,d\nu\big)^{-1}$. The map $y\mapsto(y,0)$ from $Y$ onto $A$ is bijective, it is measurable and has a
measurable inverse, and it takes $\nu$ to the normalised restriction of $\widehat\nu_h$ to $A$. By
{prf:ref}`cor-return-to-the-base-of-a-tower` it takes $S$ to the restriction of $(S_h)_A$ to $A$. So the claim follows from
{prf:ref}`thm-entropy-of-induced-maps` and {prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`.
:::

:::{prf:corollary} Entropy and Kakutani equivalence
:label: cor-entropy-zero-and-kakutani-equivalence

Let $T_1$ and $T_2$ be measurable automorphisms that are ergodic for the probability measures $\mu_1$ on $X_1$ and $\mu_2$ on $X_2$. Suppose
that they are Kakutani equivalent, and let $A_1\subseteq X_1$ and $A_2\subseteq X_2$ be sets of positive measure such that the maps induced
on them are isomorphic modulo null sets for the normalised restrictions of the measures. Then

$$
\frac{h_{\mu_1}(T_1)}{\mu_1(A_1)}=\frac{h_{\mu_2}(T_2)}{\mu_2(A_2)} .
$$

So the two entropies are both $0$, or both positive and finite, or both infinite.
:::

:::{prf:proof}
By {prf:ref}`thm-entropy-of-induced-maps` the two sides are the entropies of the maps induced on $A_1$ and on $A_2$. They are equal by
{prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`. Since $\mu_1(A_1)$ and $\mu_2(A_2)$ are positive and finite, the last claim
follows.
:::

:::{prf:example} Entropy of induced maps
:label: ex-entropy-of-induced-maps

Let $\lambda$ be the Haar measure on $\mathbb{T}=\mathbb{R}/\mathbb{Z}$ with $\lambda(\mathbb{T})=1$, and let
$\pi\colon\mathbb{R}\to\mathbb{T}$ be the projection.

1. Let $E_2(u)=2u$ on $\mathbb{T}$, and let $A=\pi([\frac12,1))$. The map that $E_2$ induces on $A$ has the entropy $2\log2$. The partition
   of $A$ into the sets with the same return time has the entropy $2\log2$ as well, and this is the largest entropy that a function $n\colon
   A\to\{1,2,\dots\}$ with the mean $2$ can have.
1. Let $\sigma$ be the one-sided or the two-sided Bernoulli shift whose base is a countable set $K$ with the probabilities $p_a$, and let
   $a\in K$ with $p_a>0$. The map that $\sigma$ induces on the set of the sequences $x$ with $x_0=a$ has the entropy $-\frac1{p_a}\sum_{b\in
   K}p_b\log p_b$.
1. The hypothesis on the orbits cannot be left out. Let $X=\{0,1\}\times\mathbb{T}$ with the measure $\mu$ that is $\frac12\lambda$ on each
   of the two circles, let $T(0,u)=(0,u)$ and $T(1,u)=(1,2u)$, and let $A=\{0\}\times\mathbb{T}$. Then $T_A$ is the identity on $A$, and it
   has the entropy $0$, but $h_\mu(T)=\frac12\log2$.
:::

:::{prf:proof}
(1) By {prf:ref}`ex-entropy-of-affine-circle-maps` the map $E_2$ preserves $\lambda$ and has the entropy $\log2$. If $0<x<1$ and
$2^{-k-1}\leq x<2^{-k}$ with $k\in\mathbb{N}$, then $\frac12\leq2^kx<1$ and $E_2^k(\pi(x))\in A$. So almost every orbit visits $A$, and
since $\lambda(A)=\frac12$, the induced map has the entropy $2\log2$ by {prf:ref}`thm-entropy-of-induced-maps`. By
{prf:ref}`ex-return-times`(2) the points of $A$ with the return time $k$ form a set of the measure $2^{-k-1}$, that is, $2^{-k}$ for the
normalised measure on $A$. So the last claims follow from {prf:ref}`lem-entropy-of-integer-valued-functions` and from
$\sum_{k\geq1}k2^{-k}=2$.

(2) By {prf:ref}`cor-bernoulli-shifts-are-ergodic` the shift is ergodic, and by {prf:ref}`thm-entropy-of-bernoulli-shifts` it has the
entropy $-\sum_bp_b\log p_b$. The set has the measure $p_a$. So {prf:ref}`thm-entropy-of-induced-maps` gives the claim.

(3) Let $\mu_0$ and $\mu_1$ be the images of $\lambda$ under $u\mapsto(0,u)$ and $u\mapsto(1,u)$. They are invariant under $T$, and
$\mu=\frac12\mu_0+\frac12\mu_1$. The entropies of $T$ for $\mu_0$ and $\mu_1$ are those of the identity map and of $E_2$, by
{prf:ref}`prop-restriction-to-a-conull-invariant-set` and {prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`, that is, $0$
({prf:ref}`cor-measure-entropy-of-periodic-maps`) and $\log2$. So $h_\mu(T)=\frac12\log2$ by
{prf:ref}`thm-entropy-is-affine-in-the-measure`(2).
:::

(sec-ei-flows)=
## The entropy of a flow

Every time map of a flow has an entropy, and it is enough to know this number for one time $t\neq0$.

:::{prf:definition} Entropy of a measurable flow
:label: def-entropy-of-a-measurable-flow

Let $\varphi$ be a measurable flow on a probability space $(X,\mu)$ that preserves $\mu$. The *entropy* of $\varphi$ for $\mu$ is the
entropy of its time map for the time $1$,

$$
h_\mu(\varphi)=h_\mu(\varphi_1)\in[0,\infty] .
$$
:::

Compare {prf:ref}`def-entropy-of-a-flow` for the topological entropy. By the following theorem $h_\mu(\varphi)$ is the entropy per unit of
time.

:::{prf:theorem} Entropy of the time maps
:label: thm-entropy-of-time-maps-of-measurable-flows

Let $\varphi$ be a measurable flow on a probability space $(X,\mu)$ that preserves $\mu$. Then

$$
h_\mu(\varphi_t)=|t|\,h_\mu(\varphi)\qquad(t\in\mathbb{R}) .
$$
:::

:::{prf:proof}
*Step 1: small times.* Let $\xi=(C_i)_{i\in I}$ be a finite partition of $X$, where $I$ has $N\geq2$ elements and some atoms may be empty,
and let $\varepsilon>0$. The partitions $\varphi_r^{-1}\xi=\xi\circ\varphi_r$ and $\xi$ differ only on the union of the sets
$\varphi_r^{-1}(C_i)\mathbin{\triangle}C_i$, whose measure tends to $0$ as $r\to0$, by {prf:ref}`cor-koopman-group-of-a-flow`(2). The bound
of {prf:ref}`thm-fano-inequality` tends to $0$ with the measure of the set on which the two partitions differ, because $\ell$ is continuous
and $\ell(0)=\ell(1)=0$. So there is $r_0>0$ with

$$
H_\mu(\varphi_r^{-1}\xi\mid\xi)<\varepsilon\qquad\text{for }0\leq r<r_0 .
$$

*Step 2: comparison of two times.* Let $0<s<r_0$, $t>0$, and $m\geq1$. For $0\leq k<m$ let $j(k)=\lfloor kt/s\rfloor$ and
$r(k)=kt-j(k)s\in[0,s)$. Let $M=j(m-1)+1$, and let $\eta=\xi^{\varphi_s}_M$, which is the join of the partitions $\varphi_{js}^{-1}\xi$ with
$0\leq j<M$. The partition $\xi^{\varphi_t}_m$ is the join of the partitions $\varphi_{kt}^{-1}\xi$ with $0\leq k<m$. By
{prf:ref}`thm-chain-rule-for-entropy`, {prf:ref}`cor-subadditivity-of-entropy`, {prf:ref}`thm-conditional-entropy-decreases`, and
{prf:ref}`prop-entropy-under-measure-preserving-maps`, for the map $\varphi_{j(k)s}$, we have

$$
\begin{aligned}
H_\mu(\xi^{\varphi_t}_m)&\leq H_\mu(\eta)+\sum_{k=0}^{m-1}H_\mu\big(\varphi_{kt}^{-1}\xi\bigm|\varphi_{j(k)s}^{-1}\xi\big)\\
&=H_\mu(\eta)+\sum_{k=0}^{m-1}H_\mu\big(\varphi_{r(k)}^{-1}\xi\bigm|\xi\big)\leq H_\mu(\xi^{\varphi_s}_M)+m\varepsilon .
\end{aligned}
$$

We divide by $m$ and let $m\to\infty$. Then $M\to\infty$ and $M/m\to t/s$, and {prf:ref}`thm-entropy-of-a-partition-as-a-limit` gives

$$
h_\mu(\varphi_t,\xi)\leq\frac ts\,h_\mu(\varphi_s,\xi)+\varepsilon\leq\frac ts\,h_\mu(\varphi_s)+\varepsilon .
$$

*Step 3: conclusion.* Let $t,u>0$. For $\xi$ and $\varepsilon$ as above let $q\geq1$ be an integer with $s=u/q<r_0$. Since
$\varphi_u=\varphi_s^q$, {prf:ref}`thm-measure-entropy-of-powers` gives $h_\mu(\varphi_s)=\frac1qh_\mu(\varphi_u)$. So
$h_\mu(\varphi_t,\xi)\leq\frac tu\,h_\mu(\varphi_u)+\varepsilon$ for every $\varepsilon>0$ and every finite partition $\xi$, and
{prf:ref}`thm-entropy-by-finite-partitions` gives $h_\mu(\varphi_t)\leq\frac tu\,h_\mu(\varphi_u)$. If $t$ and $u$ are interchanged, one
obtains the opposite inequality. For $u=1$ this is the claim for $t>0$. For $t<0$ it follows from
{prf:ref}`thm-measure-entropy-of-the-inverse`, since $\varphi_t$ is the inverse of $\varphi_{|t|}$, and for $t=0$ the entropy of the
identity map $\varphi_0=\varphi_1^0$ is $0$ by {prf:ref}`thm-measure-entropy-of-powers`.
:::

So the flow $t\mapsto\varphi_{ct}$, for which the time runs $c$ times as fast, has the entropy $|c|\,h_\mu(\varphi)$. The rules for maps
give rules for flows.

:::{prf:proposition} Factors, isomorphisms, and products of flows
:label: prop-rules-for-the-entropy-of-a-measurable-flow

Let $\varphi$ and $\psi$ be measurable flows on the probability spaces $(X,\mu)$ and $(W,\kappa)$ that preserve the measures.

1. If $\psi$ is a factor of $\varphi$, then $h_\kappa(\psi)\leq h_\mu(\varphi)$.
1. If $\varphi$ and $\psi$ are isomorphic modulo null sets, in particular if they are strictly isomorphic, then
   $h_\kappa(\psi)=h_\mu(\varphi)$.
1. The maps $\varphi_t\times\psi_t$ form a measurable flow on $X\times W$ that preserves $\mu\otimes\kappa$, and its entropy is
   $h_\mu(\varphi)+h_\kappa(\psi)$.
:::

:::{prf:proof}
(1) A factor map between the flows is a factor map between the time maps for the time $1$. So the claim is
{prf:ref}`thm-measure-entropy-of-factors`(2).

(2) If the flows are isomorphic modulo null sets, then each of them is a factor of the other one, and (1) applies twice. Strictly isomorphic
flows are isomorphic modulo null sets by {prf:ref}`prop-strict-isomorphisms-of-flows`(1).

(3) The map $(t,x,w)\mapsto(\varphi_t(x),\psi_t(w))$ is measurable, and $\varphi_t\times\psi_t$ preserves $\mu\otimes\kappa$ by
{prf:ref}`prop-skew-products`. The entropy of $\varphi_1\times\psi_1$ is given by {prf:ref}`thm-measure-entropy-of-products`.
:::

(sec-ei-circle-extensions)=
## Rotations in the fibres

For the special flows we need a case in which the entropy of a skew product is the entropy of the base. The reason is that rotations of a
circle cut the circle into few pieces: $n$ rotated copies of a partition into $r$ arcs give at most $nr$ arcs, and the logarithm of this
number grows more slowly than $n$.

:::{prf:proposition} Skew products with rotations of a circle
:label: prop-entropy-of-circle-extensions

Let $S\colon Y\to Y$ be a measurable map that preserves a probability measure $\nu$ on $Y$. Let $\tau>0$, let $\lambda_\tau$ be the Haar
probability measure of $K=\mathbb{R}/\tau\mathbb{Z}$, and let $c\colon Y\to K$ be measurable. The map

$$
U(y,s)=(S(y),\,s+c(y))\qquad\text{on }Y\times K
$$

preserves $\nu\otimes\lambda_\tau$, and $h_{\nu\otimes\lambda_\tau}(U)=h_\nu(S)$.
:::

:::{prf:proof}
Let $\varrho=\nu\otimes\lambda_\tau$. Since translations preserve $\lambda_\tau$, the map $U$ preserves $\varrho$ by
{prf:ref}`prop-skew-products`. The projection of $Y\times K$ onto $Y$ is a factor map from $U$ to $S$, and so $h_\nu(S)\leq h_\varrho(U)$ by
{prf:ref}`thm-measure-entropy-of-factors`(2).

*The partitions.* For $r\in\mathbb{N}$ let $\iota_r$ be the partition of $K$ into the images of the intervals
$[j2^{-r}\tau,(j+1)2^{-r}\tau)$ with $0\leq j<2^r$. A partition $\zeta$ of $Y$ and the partition $\iota_r$ are also regarded as partitions
of $Y\times K$, by $\zeta(y,s)=\zeta(y)$ and $\iota_r(y,s)=\iota_r(s)$. Let $\mathcal{R}$ be the set of the finite unions of sets $B\times
J$, where $B\subseteq Y$ is measurable and $J$ is an atom of some $\iota_r$. Since $\iota_{r+1}$ refines $\iota_r$, every set in
$\mathcal{R}$ is a union of sets $B_J\times J$, where $J$ runs through the atoms of one partition $\iota_r$. So $\mathcal{R}$ is an algebra,
and it generates the product $\sigma$-algebra, because the atoms of all partitions $\iota_r$ generate the Borel sets of $K$. If the atoms of
a finite partition $\alpha$ of $Y\times K$ belong to $\mathcal{R}$, then there are $r\in\mathbb{N}$ and a finite partition $\zeta$ of $Y$
such that $\zeta\vee\iota_r$ refines $\alpha$. So by {prf:ref}`thm-entropy-by-partitions-in-an-algebra` and
{prf:ref}`prop-rules-for-the-entropy-of-a-partition`(2) it suffices to prove that $h_\varrho(U,\zeta\vee\iota_r)\leq h_\nu(S)$ for every
finite partition $\zeta$ of $Y$ and every $r\in\mathbb{N}$.

*Words over a fixed point of the base.* Fix $\zeta$, $r$, and $n\geq1$, and write $\iota=\iota_r$. With $c_k(y)=\sum_{i<k}c(S^i(y))$ we have

$$
\iota^U_n(y,s)=\big(\iota(s),\iota(s+c_1(y)),\dots,\iota(s+c_{n-1}(y))\big) .
$$

Let $y$ be fixed. For $0\leq k<n$ the function $s\mapsto\iota(s+c_k(y))$ is constant on each of $2^r$ half-open arcs. The initial points of
all these arcs, for $k=0,\dots,n-1$, are at most $n2^r$ points of $K$. They divide $K$ into at most $n2^r$ half-open arcs, and the word
$\iota^U_n(y,s)$ is constant for $s$ in each of them. So it takes at most $n2^r$ values if $y$ is fixed. Let $V$ be the finite set of all
words of length $n$ in the indices of the atoms of $\iota$. For $w\in V$ let $E_w=\{(y,s):\iota^U_n(y,s)=w\}$ and
$p_w(y)=\lambda_\tau(\{s\in K:(y,s)\in E_w\})$. The functions $p_w$ are measurable ({prf:ref}`thm-tonelli`), and by
{prf:ref}`thm-largest-entropy-of-a-partition`, applied to a partition of $K$,

$$
\sum_{w\in V}\ell(p_w(y))\leq\log(n2^r)\qquad(y\in Y) .
$$

*A partition of the base.* The function $\ell$ is uniformly continuous on $[0,1]$. Let $q\geq1$ be an integer such that
$|\ell(a)-\ell(b)|\leq1/|V|$ for all $a,b\in[0,1]$ with $|a-b|\leq1/q$. Let $\zeta_0$ be the finite partition $y\mapsto(\lfloor
q\,p_w(y)\rfloor)_{w\in V}$ of $Y$. Let $Z$ be an atom of $\zeta_0$ with $\nu(Z)>0$, and let

$$
\overline p_w=\frac1{\nu(Z)}\int_Zp_w\,d\nu=\frac{\varrho(E_w\cap(Z\times K))}{\varrho(Z\times K)} .
$$

For $y\in Z$ we have $|\overline p_w-p_w(y)|\leq1/q$ for every $w$, and so $\sum_w\ell(\overline p_w)\leq\log(n2^r)+1$. By
{prf:ref}`thm-conditional-entropy-given-a-partition`, $H_\varrho(\iota^U_n\mid\zeta_0)$ is the mean of these sums over the atoms $Z$ of
$\zeta_0$ with the weights $\nu(Z)$. Therefore

$$
H_\varrho(\iota^U_n\mid\zeta_0)\leq\log(n2^r)+1 .
$$ (eq-words-over-the-base)

*Long words.* Let $\zeta_1=\zeta\vee\zeta_0$, and let $b\geq1$. The partition $(\zeta_1\vee\iota)^U_{bn}$ is the join of $(\zeta_1)^U_{bn}$
and of the partitions $U^{-jn}(\iota^U_n)$ with $0\leq j<b$, and $(\zeta_1)^U_{bn}$ refines $U^{-jn}\zeta_0$ for each of these $j$. So by
{prf:ref}`thm-chain-rule-for-entropy`, {prf:ref}`cor-subadditivity-of-entropy`, {prf:ref}`thm-conditional-entropy-decreases`,
{prf:ref}`prop-entropy-under-measure-preserving-maps`, and {eq}`eq-words-over-the-base`

$$
\begin{aligned}
H_\varrho\big((\zeta_1\vee\iota)^U_{bn}\big)
&\leq H_\varrho\big((\zeta_1)^U_{bn}\big)+\sum_{j=0}^{b-1}H_\varrho\big(U^{-jn}(\iota^U_n)\bigm|U^{-jn}\zeta_0\big)\\
&\leq H_\nu\big((\zeta_1)^S_{bn}\big)+b\big(\log(n2^r)+1\big) .
\end{aligned}
$$

We divide by $bn$ and let $b\to\infty$. By {prf:ref}`thm-entropy-of-a-partition-as-a-limit` we obtain

$$
\begin{aligned}
h_\varrho(U,\zeta\vee\iota)&\leq h_\varrho(U,\zeta_1\vee\iota)\leq h_\nu(S,\zeta_1)+\frac{\log(n2^r)+1}n\\
&\leq h_\nu(S)+\frac{\log n+r\log2+1}n .
\end{aligned}
$$

The left side does not depend on $n$, and the last term tends to $0$ as $n\to\infty$.
:::

(sec-ei-special-flows)=
## Special flows

Let $S$ be a measurable automorphism of a measurable space $Y$ that preserves a probability measure $\nu$, and let $f\colon Y\to(0,\infty)$
be a measurable function with $\int f\,d\nu<\infty$. The special flow $S^f$ preserves the probability measure $\widehat\nu^f=\big(\int
f\,d\nu\big)^{-1}\nu^f$ on the space $Y^f$ of the points $(y,s)$ with $0\leq s<f(y)$ ({prf:ref}`def-special-flow` and
{prf:ref}`prop-special-flows-are-measurable-flows`(3)). The mean time from one passage through the base to the next one is $\int f\,d\nu$.

:::{prf:theorem} Abramov's formula for special flows
:label: thm-entropy-of-special-flows

Let $S$ be a measurable automorphism of a measurable space $Y$ that preserves the probability measure $\nu$, and let $f\colon
Y\to(0,\infty)$ be measurable with $\int f\,d\nu<\infty$. Then

$$
h_{\widehat\nu^f}(S^f)=\frac{h_\nu(S)}{\int f\,d\nu} .
$$

The map $S$ need not be ergodic.
:::

:::{prf:proof}
*Step 1: functions with a positive lower bound.* Suppose that $f\geq\tau$ for a number $\tau>0$. Then $Y_\infty=Y$. Let $T=S^f_\tau$ and
$A=Y\times[0,\tau)\subseteq Y^f$. Let $(y,s)\in Y^f$, and let $k\in\mathbb{N}$ be the least number with $s+k\tau\geq f(y)$. Then $k\geq1$
and $0\leq s+k\tau-f(y)<\tau\leq f(S(y))$, and so $T^k(y,s)=(S(y),s+k\tau-f(y))\in A$. Hence every orbit of $T$ visits $A$. We have
$\widehat\nu^f(A)=\tau/\int f\,d\nu$. The projection from $[0,\tau)$ onto $\mathbb{R}/\tau\mathbb{Z}$ is bijective, it is measurable and has
a measurable inverse, and so the normalised restriction of $\widehat\nu^f$ to $A$ corresponds to the measure $\nu\otimes\lambda_\tau$ on
$Y\times(\mathbb{R}/\tau\mathbb{Z})$. By {prf:ref}`prop-return-of-a-time-map-to-a-strip`(1) the restriction of $T_A$ to $A$ corresponds to
the map $U(y,s)=(S(y),s-f(y)\bmod\tau)$. By {prf:ref}`thm-entropy-of-induced-maps` and {prf:ref}`prop-entropy-of-circle-extensions`

$$
h_{\widehat\nu^f}(S^f_\tau)=\widehat\nu^f(A)\,h_{\nu\otimes\lambda_\tau}(U)=\frac\tau{\int f\,d\nu}\,h_\nu(S) .
$$

By {prf:ref}`thm-entropy-of-time-maps-of-measurable-flows` the left side is $\tau\,h_{\widehat\nu^f}(S^f)$. This proves the formula.

*Step 2: functions with a positive lower bound on a set that is visited.* Suppose that there is $\tau>0$ such that for almost every $y\in Y$
there is $n\in\mathbb{Z}$ with $S^n(y)\in A$, where $A=\{f\geq\tau\}$. By {prf:ref}`thm-entropy-of-induced-maps` we have $\nu(A)>0$ and
$h_\nu(S)=\nu(A)\,h_{\overline\nu_A}(S_A)$. Let $A_1$, $R$, and $f_A$ be as in {prf:ref}`prop-special-flows-over-induced-maps`. So $A_1$ is
a conull subset of $A$, $R$ is the restriction of $S_A$ to $A_1$, we have $f_A\geq f\geq\tau$ on $A_1$, and the flow $S^f$ for the measure
$\nu^f$ is strictly isomorphic to the special flow $R^{f_A}$ for the measure $(\nu_{A_1})^{f_A}$. Let
$\kappa=\overline\nu_{A_1}=\nu(A)^{-1}\nu_{A_1}$. The two flows remain strictly isomorphic if both measures are divided by their common
total mass $\int f\,d\nu=\int_{A_1}f_A\,d\nu$, and then the second measure becomes $\widehat\kappa^{f_A}$. By
{prf:ref}`prop-restriction-to-a-conull-invariant-set` and {prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant` we have
$h_\kappa(R)=h_{\overline\nu_A}(S_A)$. So {prf:ref}`prop-rules-for-the-entropy-of-a-measurable-flow`(2) and Step 1 for $R$, $\kappa$, and
$f_A$ give

$$
h_{\widehat\nu^f}(S^f)=h_{\widehat\kappa^{f_A}}(R^{f_A})=\frac{h_\kappa(R)}{\int f_A\,d\kappa}
=\frac{\nu(A)\,h_{\overline\nu_A}(S_A)}{\int f\,d\nu}=\frac{h_\nu(S)}{\int f\,d\nu} .
$$

*Step 3: the general case.* For $k\geq1$ let $Y_k=\bigcup_{n\in\mathbb{Z}}S^n(\{f\geq\frac1k\})$. These sets increase with $k$, they satisfy
$S^{-1}(Y_k)=Y_k$, and their union is $Y$, because $f>0$. We omit the finitely many $k$ with $\nu(Y_k)=0$. For the other ones let
$\nu_k(B)=\nu(B\cap Y_k)/\nu(Y_k)$. This is a probability measure on $Y$ that is preserved by $S$, and $\int
f\,d\nu_k=\nu(Y_k)^{-1}\int_{Y_k}f\,d\nu$ is finite. For $\nu_k$-almost every $y$ there is $n\in\mathbb{Z}$ with $f(S^n(y))\geq\frac1k$. So
Step 2 gives

$$
h_{\widehat{\nu_k}^f}(S^f)=\frac{h_{\nu_k}(S)}{\int f\,d\nu_k}=\frac{\nu(Y_k)\,h_{\nu_k}(S)}{\int_{Y_k}f\,d\nu} .
$$

Let $X_k=\{(y,s)\in Y^f:y\in Y_k\}$, and let $T=S^f_1$. By the definition of the special flow the sets $X_k$ are invariant under $S^f$. So
$T^{-1}(X_k)=X_k$. They increase with $k$, and their union is $Y^f$. We have $\widehat\nu^f(X_k)=\big(\int
f\,d\nu\big)^{-1}\int_{Y_k}f\,d\nu$, and the normalised restriction of $\widehat\nu^f$ to $X_k$ is $\widehat{\nu_k}^f$, as a measure on
$Y^f$. By {prf:ref}`lem-entropy-on-increasing-invariant-sets`, applied first to $T$ and then to $S$,

$$
h_{\widehat\nu^f}(S^f)=\lim_{k\to\infty}\widehat\nu^f(X_k)\,h_{\widehat{\nu_k}^f}(S^f)
=\frac1{\int f\,d\nu}\lim_{k\to\infty}\nu(Y_k)\,h_{\nu_k}(S)=\frac{h_\nu(S)}{\int f\,d\nu} .
$$
:::

If the function has a positive lower bound, then the special flow has no other invariant probability measures than those of the theorem. So
the formula determines all its entropies.

:::{prf:corollary} Entropies of a special flow
:label: cor-invariant-measures-of-special-flows-and-entropy

Let $S$ be a measurable automorphism of a measurable space $Y$, let $c>0$, and let $f\colon Y\to[c,\infty)$ be measurable. For every
probability measure $\varrho$ on $Y^f$ that is preserved by $S^f$ there is exactly one probability measure $\nu$ on $Y$ that is preserved by
$S$ and satisfies $\int f\,d\nu<\infty$ and $\varrho=\widehat\nu^f$, and

$$
h_\varrho(S^f)=\frac{h_\nu(S)}{\int f\,d\nu} .
$$

In particular $h_\varrho(S^f)=0$ if and only if $h_\nu(S)=0$.
:::

:::{prf:proof}
Here $Y_\infty=Y$, because $f_n\geq nc$ for $n\geq0$ and $f_n\leq nc$ for $n<0$. So the first claim is
{prf:ref}`prop-invariant-measures-of-special-flows`(2), and the formula is {prf:ref}`thm-entropy-of-special-flows`.
:::

A special flow can also be used as a clock for another flow. This gives the entropy of a skew product in which the time that passes in the
fibre depends on the point of the base.

:::{prf:corollary} Entropy of skew products with a flow in the fibres
:label: cor-entropy-of-skew-products-with-a-flow

Let $S$, $\nu$, and $f$ be as in {prf:ref}`thm-entropy-of-special-flows`, and let $\psi$ be a measurable flow on a probability space
$(W,\kappa)$ that preserves $\kappa$. The map

$$
P(y,w)=\big(S(y),\,\psi_{f(y)}(w)\big)
$$

is a measurable automorphism of $Y\times W$ that preserves $\nu\otimes\kappa$, and

$$
h_{\nu\otimes\kappa}(P)=h_\nu(S)+h_\kappa(\psi)\int f\,d\nu .
$$

In particular $P$ has the same entropy as $S$ if $\psi$ has the entropy $0$.
:::

:::{prf:proof}
By {prf:ref}`lem-divergence-of-sums-of-a-positive-function` we have $\nu(Y\setminus Y_\infty)=0$. So
{prf:ref}`prop-products-of-special-flows-with-flows` shows that $P$ is a measurable automorphism that preserves $\nu\otimes\kappa$, and that
the special flow over $P$ under the function $(y,w)\mapsto f(y)$ is strictly isomorphic to the flow with the time maps $S^f_t\times\psi_t$,
for the measures $(\nu\otimes\kappa)^f$ and $\nu^f\otimes\kappa$. Both measures have the total mass $\int f\,d\nu$, and we divide them by
this number. By {prf:ref}`thm-entropy-of-special-flows` for $P$ and for $S$ and by
{prf:ref}`prop-rules-for-the-entropy-of-a-measurable-flow`(2) and (3) we obtain

$$
\frac{h_{\nu\otimes\kappa}(P)}{\int f\,d\nu}=h_{\widehat\nu^f}(S^f)+h_\kappa(\psi)=\frac{h_\nu(S)}{\int f\,d\nu}+h_\kappa(\psi) .
$$
:::

A time change of an ergodic flow multiplies the entropy by a positive number. This is not so for flows that are not ergodic. Among the time
changes of such a flow, in the sense of {prf:ref}`def-time-change-of-a-flow`, are the same flow $\varphi$ with another equivalent invariant
probability measure, and this measure may give larger weights to infinitely many invariant parts on which the entropies are large, so that a
finite entropy becomes infinite.

:::{prf:corollary} Entropy and time changes
:label: cor-entropy-and-time-changes

Let $\varphi$ be a measurable flow on a probability space $(X,\mu)$ that is ergodic for $\mu$.

1. Let $p\colon X\to(0,\infty)$ be measurable with $m=\int p\,d\mu<\infty$, and let $\psi$ be the time change of $\varphi$ by the density
   $p$, which preserves the probability measure $\mu'=\frac1mp\mu$ ({prf:ref}`prop-time-change-by-a-density`). Then
   $h_{\mu'}(\psi)=\frac1mh_\mu(\varphi)$.
1. Let $\varphi'$ be an ergodic measurable flow on a probability space that is isomorphic to $\varphi$ up to a time change. Then the
   entropies of $\varphi$ and of $\varphi'$ are both $0$, or both positive and finite, or both infinite.
1. If $S$ is a cross-section of $\varphi$, for the probability measure $\nu$, then $h_\nu(S)$ and $h_\mu(\varphi)$ are both $0$, or both
   positive and finite, or both infinite.
:::

:::{prf:proof}
(3) The flow $\varphi$ is strictly isomorphic to a special flow $S^f$ with $0<\int f\,d\nu<\infty$. So $h_\nu(S)=h_\mu(\varphi)\int f\,d\nu$
by {prf:ref}`thm-entropy-of-special-flows` and {prf:ref}`prop-rules-for-the-entropy-of-a-measurable-flow`(2).

(1) Suppose first that every measurable set has the $\mu$-measure $0$ or $1$. Since $\mu'$ has the same null sets as $\mu$, the same holds
for $\mu'$. So every countable partition has the entropy $0$ for both measures, and both sides of the equation are $0$. Otherwise there are,
by {prf:ref}`thm-ambrose-representation-theorem`, a measurable automorphism $S$ of a probability space $(Y,\nu)$ that preserves $\nu$, a
measurable function $f\colon Y\to(0,\infty)$ with $\int f\,d\nu<\infty$, and a strict isomorphism $\theta\colon X_0\to X'_0$ from $\varphi$
to $S^f$, for the measure $\widehat\nu^f$. Let $p'$ be the function on $Y^f$ that is equal to $p\circ\theta^{-1}$ on $X'_0$ and to $1$ on
the complement. Then $\int p'\,d\widehat\nu^f=m$, and for $x\in X_0$ and $t\in\mathbb{R}$ we have

$$
\int_0^tp'\big(S^f_s(\theta(x))\big)\,ds=\int_0^tp(\varphi_s(x))\,ds .
$$

Let $\psi'$ be the time change of $S^f$ by the density $p'$. By the construction in {prf:ref}`prop-time-change-by-a-density`(1) there is a
conull measurable set $X_1\subseteq X_0$, invariant under $\varphi$ and hence under $\psi$, such that $\theta(\psi_u(x))=\psi'_u(\theta(x))$
for all $x\in X_1$ and $u\in\mathbb{R}$. Since $\theta$ takes $p\mu$ to $p'\widehat\nu^f$, it restricts to a strict isomorphism from $\psi$
to $\psi'$. By {prf:ref}`prop-time-change-by-a-density`(2) the flow $\psi'$ is strictly isomorphic to $S^g$ for a measurable function
$g\colon Y\to(0,\infty)$ with $\int g\,d\nu=\int p'\,d\nu^f=m\int f\,d\nu$. So {prf:ref}`prop-rules-for-the-entropy-of-a-measurable-flow`(2)
and {prf:ref}`thm-entropy-of-special-flows` give

$$
h_{\mu'}(\psi)=h_{\widehat\nu^g}(S^g)=\frac{h_\nu(S)}{m\int f\,d\nu}=\frac1mh_{\widehat\nu^f}(S^f)=\frac1mh_\mu(\varphi) .
$$

(2) By {prf:ref}`prop-rules-for-the-entropy-of-a-measurable-flow`(2) we may suppose that $\varphi'$ is a time change of $\varphi$. If every
measurable set has the $\mu$-measure $0$ or $1$, then the same holds for the measure that belongs to $\varphi'$, which is equivalent to
$\mu$, and both entropies are $0$. Otherwise $\varphi$ has a cross-section by {prf:ref}`thm-ambrose-representation-theorem`, and by
{prf:ref}`thm-cross-sections-and-time-changes`(1) the flow $\varphi'$ is strictly isomorphic to a time change of $\varphi$ by a density. So
the claim follows from (1), because $0<m<\infty$.
:::

:::{prf:example} Entropy of special flows
:label: ex-entropy-of-special-flows

Let $\mathbb{T}=\mathbb{R}/\mathbb{Z}$, let $\pi\colon\mathbb{R}^d\to\mathbb{T}^d$ be the projection, and let $\lambda$ be the Haar
probability measure of the torus in question.

1. Every linear flow $\varphi_t(u)=u+\pi(tv)$ on $\mathbb{T}^d$ has the entropy $0$ for $\lambda$. If it is ergodic, then all its time
   changes by a density have the entropy $0$. All special flows over a translation of $\mathbb{T}^d$, under a measurable function with
   values in $(0,\infty)$ and with a finite integral, have the entropy $0$ for the measure $\widehat\lambda^f$.
1. Let $\sigma$ be the shift of $\{0,1\}^{\mathbb{Z}}$ with the Bernoulli measure $\nu$ for the probabilities $\frac12$ and $\frac12$, let
   $a,b>0$, and let $f(x)=a$ if $x_0=0$ and $f(x)=b$ if $x_0=1$. The special flow $\sigma^f$ has the entropy $\frac{2\log2}{a+b}$ for
   $\widehat\nu^f$. So every number in $(0,\infty)$ is the entropy of such a flow.
1. Let $T_P$ be the cat map of $\mathbb{T}^2$, and let $f\colon\mathbb{T}^2\to(0,\infty)$ be measurable with $\int f\,d\lambda<\infty$. The
   special flow over $T_P$ under $f$ has the entropy $\big(\int f\,d\lambda\big)^{-1}\log\frac{3+\sqrt5}2$. For every $v\in\mathbb{R}^d$ the
   map $(u,w)\mapsto(T_P(u),\,w+\pi(f(u)v))$ of $\mathbb{T}^2\times\mathbb{T}^d$ has the same entropy as $T_P$, which is
   $\log\frac{3+\sqrt5}2$.
:::

:::{prf:proof}
(1) A translation of $\mathbb{T}^d$ is a product of $d$ rotations of $\mathbb{T}$, and rotations of $\mathbb{T}$ have the entropy $0$
({prf:ref}`ex-entropy-of-affine-circle-maps`). So translations of $\mathbb{T}^d$ have the entropy $0$ by
{prf:ref}`thm-measure-entropy-of-products`. The time map $\varphi_1$ is a translation. The other claims follow from
{prf:ref}`cor-entropy-and-time-changes`(1) and {prf:ref}`thm-entropy-of-special-flows`.

(2) The shift has the entropy $\log2$ by {prf:ref}`thm-entropy-of-bernoulli-shifts`, and $\int f\,d\nu=\frac{a+b}2$. So
{prf:ref}`thm-entropy-of-special-flows` gives the formula. For $a=b$ the entropy is $\frac1a\log2$.

(3) The eigenvalues of the matrix $P$ of the cat map are $\frac{3+\sqrt5}2>1$ and $\frac{3-\sqrt5}2\in(0,1)$ ({prf:ref}`ex-cat-map`). So
$h_\lambda(T_P)=\log\frac{3+\sqrt5}2$ by {prf:ref}`thm-haar-entropy-of-toral-endomorphisms`. The claims follow from
{prf:ref}`thm-entropy-of-special-flows`, from (1), and from {prf:ref}`cor-entropy-of-skew-products-with-a-flow` for the linear flow
$\psi_t(w)=w+\pi(tv)$.
:::

% history

The two formulas were proved by Abramov in two notes of 1959, for automorphisms of Lebesgue spaces. The first note is on induced
transformations, which are called derived automorphisms there. It proves the relation $h(T)=\mu(E)\,h(T_E)$ for every measurable set $E$
such that the sets $T^n(E)$ with $n\geq0$ cover the space (Theorem 2, p. 650 of {cite}`Abramov1959Induced`). Abramov writes that Rokhlin,
under whose guidance the note was written, had stated the formula as a conjecture (p. 647 of {cite}`Abramov1959Induced`). The second note
proves the formula for the special flow over an automorphism, under a function with a positive lower bound (Theorem 1, pp. 874–875 of
{cite}`Abramov1959`), and adds that the lower bound can be avoided without new ideas (p. 875 of {cite}`Abramov1959`). The proof applies the
first note to the map that a time map of the flow induces on a strip above the base, and it uses a lemma on skew products with rotations of
a circle (Lemma, pp. 873–874 of {cite}`Abramov1959`). The representation of measurable flows by special flows then gives the equation
$h(\varphi_t)=|t|\,h(\varphi_1)$ for every measurable flow (Theorem 2, p. 875 of {cite}`Abramov1959`). Kolmogorov had asked whether the
entropies of the time maps for two times are in the ratio of the times also if this ratio is irrational (p. 873 of {cite}`Abramov1959`). The
survey of Cornfeld and Sinai states the relation $h(T_E)=\mu(E)^{-1}h(T)$ for ergodic automorphisms of Lebesgue spaces and for sets $E$ of
positive measure, says that it is known as Abramov's formula, and adds the corresponding formula for towers (p. 39 of
{cite}`CornfeldSinai1989Entropy`). It defines the entropy of a flow as that of its time map for the time $1$, and it attributes to Abramov
the theorem on the entropies of the time maps and on the entropy of the special flow over an ergodic automorphism (Definition 2.3 and
Theorem 2.1, p. 39 of {cite}`CornfeldSinai1989Entropy`).

In 1971 Ito gave a proof of the equation for the time maps that needs neither the representation of flows nor the formulas for induced maps
and for skew products. It compares the partitions that belong to two times, one of them small, and it works on every probability space for
flows such that $\mu(\varphi_t(A)\mathbin{\triangle}A)\to0$ as $t\to0$ for every measurable set $A$. Ito adds that Maruyama had pointed out
that this continuity can take the place of the measurability of the flow, and that the paper is chiefly due to work of Pinsker (pp. 1–4 of
{cite}`Ito1971`). The proof of {prf:ref}`thm-entropy-of-time-maps-of-measurable-flows` is of the same kind.

The lecture notes of Fisher and Hasselblatt on hyperbolic flows, of 2018, prove the formula for induced maps for bijective maps and for sets
that almost every orbit visits, without ergodicity, by a comparison of the information in the partitions of $X$ and of $A$, and they
attribute the proof to Neveu (Theorem 11.3.36 and its proof, pp. 573–576 of {cite}`FisherHasselblatt2018`). They derive the formula for
special flows, for functions with a positive lower bound, from the map that a time map induces on a strip above the base, and from the
statement of {prf:ref}`prop-entropy-of-circle-extensions` (Theorem 4.1.4, p. 191, and Proposition 11.3.32, pp. 571–572 of
{cite}`FisherHasselblatt2018`). Step 1 in the proof of {prf:ref}`thm-entropy-of-special-flows` and the proof of
{prf:ref}`prop-entropy-of-circle-extensions` follow these notes. In the notes the equation for the time maps is a corollary of a formula for
time changes (Theorems 4.1.8 and 4.1.9, p. 192, and Corollary 4.1.10, p. 193 of {cite}`FisherHasselblatt2018`). This formula is printed with
the factor $\int\varrho\,d\mu$. For the time change by a density $\varrho$ as the notes define it, with the invariant measure that has the
density $\varrho$ up to a constant factor (Proposition 3.5.3, p. 175, and Theorem 3.5.4, p. 176 of {cite}`FisherHasselblatt2018`), the
factor is the reciprocal of this number, as in {prf:ref}`cor-entropy-and-time-changes`(1). For a constant density $c$ the time maps of the
time change are the maps $\varphi_{t/c}$, and so the factor is $1/c$.

Abramov's formula shows that the properties of having zero, positive and finite, or infinite entropy are invariant under Kakutani
equivalence. For a long time no other invariants were known. In the 1970s Feldman gave examples of maps that belong to the same one of the
three classes and are not equivalent (p. 52 of {cite}`CornfeldSinai1989Entropy`). Each class contains uncountably many ergodic maps no two
of which are Kakutani equivalent; this was proved by Katok and, independently, by Ornstein, Rudolph, and Weiss, as Gerber and Kunde report
(p. 529 of {cite}`GerberKunde2025`). So the converse of {prf:ref}`cor-entropy-zero-and-kakutani-equivalence` is false in each of the three
cases.

The formula is also the basis of an entropy for maps that preserve an infinite measure. Krengel defined in 1967 the entropy of a
conservative map $S$ that preserves a $\sigma$-finite measure $\mu$ as the supremum of the numbers $\mu(E)\,h(S_E)$ for the sets $E$ of
finite positive measure. By Abramov's formula the number $\mu(E)\,h(S_E)$ is the same for all such sets $E$ that are visited by almost every
orbit, as Danilenko and Silva note in their survey (p. 269 of {cite}`DanilenkoSilva2023`).

% formalisation-note

The formalisation link on this page points to Tau Ceti (by the Tau Ceti contributors). The file
`TauCeti/Dynamics/Ergodic/MeasureEntropy/Iterate.lean` contains the entropy of the iterates and of the inverse of a map that preserves a
probability measure. Applied to the time map for the time $1$, these two theorems give the case of an integer $t$ of
{prf:ref}`thm-entropy-of-time-maps-of-measurable-flows`. The entropy of a flow, the case of a real number $t$, special flows, and Abramov's
formulas for induced maps and for special flows are not in this file.
