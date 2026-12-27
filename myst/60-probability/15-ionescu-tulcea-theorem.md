(sec-ionescu-tulcea-theorem)=
# The Ionescu Tulcea theorem

A random sequence is often described step by step: the distribution of the first point is given, and for every $n$ a rule says how the
next point is distributed if the first points are known. The Ionescu Tulcea theorem says that such rules always determine a probability
measure on the space of all infinite sequences. In contrast to Kolmogorov's extension theorem, it needs no topology and no other
hypothesis on the spaces in which the points lie. In particular, it gives the existence of Markov chains with an arbitrary measurable
space of states.

This page contains, as its main result, the Ionescu Tulcea theorem in the form in which it gives a kernel from the finite initial
sequences to the infinite sequences ({prf:ref}`thm-ionescu-tulcea`).

It also contains the distributions of the finite sequences ({prf:ref}`def-kernels-of-finite-trajectories`) with their properties
({prf:ref}`prop-kernels-of-finite-trajectories`); the measure on the infinite sequences for a given distribution of the first point
({prf:ref}`cor-random-sequence-from-kernels`); the conditional expectations with respect to this measure
({prf:ref}`prop-conditional-expectations-of-trajectories`); the definition of Markov chains ({prf:ref}`def-markov-chain`),
their existence ({prf:ref}`cor-existence-of-markov-chains`), and the Markov property ({prf:ref}`thm-markov-property`); and the
extension of projective sequences of measures on standard Borel spaces
({prf:ref}`cor-projective-sequences-on-standard-borel-spaces`).

**Conventions.** On this page $X_0,X_1,X_2,\dots$ are nonempty measurable spaces. For $n\geq0$ we write
$X^{(n)}=X_0\times\dots\times X_n$, and $X^{(\infty)}=\prod_{i\geq0}X_i$ is the space of all sequences $(x_0,x_1,\dots)$ with
$x_i\in X_i$. These products have the product $\sigma$-algebras. For $m\leq n\leq\infty$ the map $p_m\colon X^{(n)}\to X^{(m)}$ sends a
sequence to its initial part $(x_0,\dots,x_m)$. For every $n\geq0$ a probability kernel $\kappa_n$ from $X^{(n)}$ to $X_{n+1}$ is given
({prf:ref}`def-transition-kernel`). Composites $\lambda\bullet\kappa$ and products $\kappa\otimes\lambda$ of kernels are defined in
{prf:ref}`def-composition-of-kernels`.

(sec-it-finite)=
## Finite sequences

:::{prf:definition} Kernels of finite sequences
:label: def-kernels-of-finite-trajectories

For $0\leq m\leq n$ let $\pi_{m,n}$ be the probability kernel from $X^{(m)}$ to $X^{(n)}$ that is defined by recursion on $n$: the kernel
$\pi_{m,m}$ is the kernel $u\mapsto\delta_u$ of the identity map, and $\pi_{m,n+1}=\pi_{m,n}\otimes\kappa_n$, where $X^{(n+1)}$ is
identified with $X^{(n)}\times X_{n+1}$.
:::

So $\pi_{m,n}(u)$ is the distribution of the initial part $(x_0,\dots,x_n)$ of a random sequence that starts with $u=(x_0,\dots,x_m)$ and
in which the point $x_{i+1}$ is chosen, for $i=m,\dots,n-1$, with the distribution $\kappa_i(x_0,\dots,x_i)$.

:::{prf:proposition} Properties of the kernels of finite sequences
:label: prop-kernels-of-finite-trajectories

Let $0\leq l\leq m\leq n$, let $u\in X^{(l)}$, and let $f\colon X^{(n)}\to[0,\infty]$ be measurable.

1. If $l<n$, then

   $$
   \begin{gathered}
   \int f\,d\pi_{l,n}(u)\\
   =\int\dots\int f(u,x_{l+1},\dots,x_n)\,d\kappa_{n-1}(u,x_{l+1},\dots,x_{n-1})(x_n)\dots d\kappa_l(u)(x_{l+1}).
   \end{gathered}
   $$

1. $\pi_{l,n}=\pi_{m,n}\bullet\pi_{l,m}$.
1. The image of $\pi_{l,n}(u)$ under $p_m\colon X^{(n)}\to X^{(m)}$ is $\pi_{l,m}(u)$. In particular $\pi_{l,n}(u)$ is concentrated on
   the sequences with the initial part $u$, that is, its image under $p_l$ is $\delta_u$.
:::

:::{prf:proof}
(1) This follows by induction on $n$ from {prf:ref}`thm-products-of-kernels`(2).

(2) For $n=m$ the claim is $\pi_{l,m}=\delta\bullet\pi_{l,m}$, where $\delta=\pi_{m,m}$ is the kernel of the identity map. Suppose that it
holds for $n$. For a measurable set $D\subseteq X^{(n)}\times X_{n+1}$ let $h(v)=\kappa_n(v)(D_v)$. By definition
$\pi_{l,n+1}(u)(D)=\int h\,d\pi_{l,n}(u)$, and by {prf:ref}`prop-composition-of-kernels`(4) this is

$$
\begin{gathered}
\int\int h\,d\pi_{m,n}(w)\,d\pi_{l,m}(u)(w)=\int\pi_{m,n+1}(w)(D)\,d\pi_{l,m}(u)(w)\\
=(\pi_{m,n+1}\bullet\pi_{l,m})(u)(D).
\end{gathered}
$$

(3) Since $\kappa_n$ is a probability kernel, the image of $\pi_{l,n+1}(u)=(\pi_{l,n}\otimes\kappa_n)(u)$ under the projection to
$X^{(n)}$ is $\pi_{l,n}(u)$ ({prf:ref}`thm-products-of-kernels`(5)). The claim follows by induction on $n$. For $m=l$ it says that the
image under $p_l$ is $\pi_{l,l}(u)=\delta_u$.
:::

(sec-it-infinite)=
## Infinite sequences

:::{prf:theorem} Ionescu Tulcea theorem
:label: thm-ionescu-tulcea

For every $m\geq0$ there is exactly one probability kernel $\pi_m$ from $X^{(m)}$ to $X^{(\infty)}$ such that, for every $u\in X^{(m)}$
and every $n\geq m$, the image of the measure $\pi_m(u)$ under $p_n\colon X^{(\infty)}\to X^{(n)}$ is $\pi_{m,n}(u)$.
:::

:::{prf:proof}
Let $\mathcal{C}$ be the set of the sets $p_n^{-1}(B)$ with $n\geq m$ and a measurable set $B\subseteq X^{(n)}$. Since
$p_n^{-1}(B)=p_{n'}^{-1}(B\times X_{n+1}\times\dots\times X_{n'})$ for $n'\geq n$, any two members of $\mathcal{C}$ can be written with
the same $n$. So $\mathcal{C}$ is an algebra of sets, and it generates the $\sigma$-algebra of $X^{(\infty)}$. In particular two
probability measures that agree on $\mathcal{C}$ are equal ({prf:ref}`thm-uniqueness-of-measures`). This proves the uniqueness.

For $j\geq m$, $v\in X^{(j)}$, and $C=p_n^{-1}(B)\in\mathcal{C}$ with $n\geq j$ let $P_v(C)=\pi_{j,n}(v)(B)$. By
{prf:ref}`prop-kernels-of-finite-trajectories`(3) this number does not depend on the choice of $n$ and $B$, because
$\pi_{j,n'}(v)(B\times X_{n+1}\times\dots\times X_{n'})=\pi_{j,n}(v)(B)$. So $P_v$ is a finitely additive function on $\mathcal{C}$ with
$P_v(X^{(\infty)})=1$. By {prf:ref}`prop-kernels-of-finite-trajectories`(1) and (2)

$$
P_v(C)=\int P_{(v,y)}(C)\,d\kappa_j(v)(y)\qquad\text{for }v\in X^{(j)}\text{ and }C\in\mathcal{C}.
$$ (eq-it-one-step)

Let $u\in X^{(m)}$. We show that $P_u$ is countably additive on $\mathcal{C}$. By {prf:ref}`thm-countably-additive-contents` it
suffices to show the following: if $C_1\supseteq C_2\supseteq\cdots$ are members of $\mathcal{C}$ and $P_u(C_k)\geq\varepsilon$ for every
$k$ with a number $\varepsilon>0$, then $\bigcap_kC_k\neq\emptyset$. For $j\geq m$ and $v\in X^{(j)}$ let $g(v)=\lim_kP_v(C_k)$; the limit
exists because the sequence is nonincreasing. We have $g(u)\geq\varepsilon$. By {eq}`eq-it-one-step` and the dominated convergence
theorem $g(v)=\int g(v,y)\,d\kappa_j(v)(y)$. If $g(v)\geq\varepsilon$, then there is a point $y\in X_{j+1}$ with $g(v,y)\geq\varepsilon$,
because $\kappa_j(v)$ is a probability measure. So we can choose, one after the other, points $x_{m+1},x_{m+2},\dots$ such that, for
$u=(x_0,\dots,x_m)$, we have $g(x_0,\dots,x_j)\geq\varepsilon$ for every $j\geq m$. Let $x=(x_0,x_1,\dots)\in X^{(\infty)}$. For given $k$
let $C_k=p_n^{-1}(B)$ with $n\geq m$, and let $v=p_n(x)$. Then $P_v(C_k)=\delta_v(B)$ and $P_v(C_k)\geq g(v)\geq\varepsilon>0$. So
$v\in B$, that is, $x\in C_k$. Hence $x\in\bigcap_kC_k$.

By {prf:ref}`thm-measure-extension` the function $P_u$ extends to a measure $\pi_m(u)$ on $X^{(\infty)}$. It is a probability measure,
and by the definition of $P_u$ it has the required images. The measurable sets $C\subseteq X^{(\infty)}$ for which the function
$u\mapsto\pi_m(u)(C)$ is measurable form a Dynkin system that contains the $\pi$-system $\mathcal{C}$, because the maps $\pi_{m,n}$ are
kernels. So this function is measurable for every measurable set $C$ ({prf:ref}`thm-pi-lambda`), and $\pi_m$ is a kernel.
:::

:::{prf:corollary} Random sequences with given transition rules
:label: cor-random-sequence-from-kernels

Let $\mu$ be a probability measure on $X_0$. There is exactly one probability measure $P$ on $X^{(\infty)}$ such that, for every $n\geq0$,
the image of $P$ under $p_n$ is $\mu\otimes\kappa_0\otimes\dots\otimes\kappa_{n-1}$. It is $P=\pi_0\bullet\mu$, and it satisfies

$$
\begin{gathered}
P(x_0\in A_0,\dots,x_n\in A_n)\\
=\int_{A_0}\int_{A_1}\dots\int_{A_n}d\kappa_{n-1}(x_0,\dots,x_{n-1})(x_n)\dots d\kappa_0(x_0)(x_1)\,d\mu(x_0)
\end{gathered}
$$

for all measurable sets $A_i\subseteq X_i$.
:::

:::{prf:proof}
The measure $\mu\otimes\kappa_0\otimes\dots\otimes\kappa_{n-1}$ is $\pi_{0,n}\bullet\mu$ by
{prf:ref}`prop-kernels-of-finite-trajectories`(1) and {prf:ref}`thm-products-of-kernels`(2). The image of $\pi_0\bullet\mu$
under $p_n$ is $\int\pi_{0,n}(x_0)\,d\mu(x_0)=\pi_{0,n}\bullet\mu$. The uniqueness follows as in the theorem. The formula is the integral
of the function $1_{A_0\times\dots\times A_n}$.
:::

If every kernel $\kappa_n$ is constant, with the value $\mu_{n+1}$, then $P$ is the product of the measures $\mu,\mu_1,\mu_2,\dots$
({prf:ref}`thm-infinite-product-measures`). In general the coordinates $x_0,x_1,\dots$ are random variables on the probability space
$(X^{(\infty)},P)$, and the following proposition says that $\kappa_n(x_0,\dots,x_n)$ is the conditional distribution of $x_{n+1}$ if the
points $x_0,\dots,x_n$ are known.

:::{prf:proposition} Conditional expectations of functions of the sequence
:label: prop-conditional-expectations-of-trajectories

Let $P$ be the measure of {prf:ref}`cor-random-sequence-from-kernels`, and let $\mathcal{F}_n$ be the $\sigma$-algebra on
$X^{(\infty)}$ that is generated by $p_n$. Let $f$ be a $P$-integrable function on $X^{(\infty)}$ with values in a Banach space. Then

$$
\mathbb{E}(f\mid\mathcal{F}_n)(x)=\int f\,d\pi_n(x_0,\dots,x_n)\qquad\text{for }P\text{-almost every }x\in X^{(\infty)}.
$$

In particular $P(x_{n+1}\in B\mid\mathcal{F}_n)=\kappa_n(x_0,\dots,x_n)(B)$ almost surely, for every measurable set $B\subseteq X_{n+1}$.
:::

:::{prf:proof}
Let $P_n$ be the image of $P$ under $p_n$, and let $q\colon X^{(n)}\times X^{(\infty)}\to X^{(\infty)}$ be the projection. We claim that
the image of $P$ under the map $x\mapsto(p_n(x),x)$ is $P_n\otimes\pi_n$. It suffices to compare the values at $A\times p_k^{-1}(B)$ for
measurable sets $A\subseteq X^{(n)}$ and $B\subseteq X^{(k)}$ with $k\geq n$. The value of the image measure is
$P(p_k^{-1}(B\cap(A\times X_{n+1}\times\dots\times X_k)))$. By {prf:ref}`prop-kernels-of-finite-trajectories`(2) this is
$\int\pi_{n,k}(v)(B\cap(A\times X_{n+1}\times\dots\times X_k))\,dP_n(v)$. Since $\pi_{n,k}(v)$ is concentrated on the sequences with the
initial part $v$, this is $\int_A\pi_{n,k}(v)(B)\,dP_n(v)=(P_n\otimes\pi_n)(A\times p_k^{-1}(B))$. The claim follows.

By {prf:ref}`thm-products-of-kernels`(3), applied to $f\circ q$, the function $v\mapsto\int f\,d\pi_n(v)$ is defined for $P_n$-almost
every $v$, and

$$
\int_{p_n^{-1}(A)}f\,dP=\int_A\int f\,d\pi_n(v)\,dP_n(v)=\int_{p_n^{-1}(A)}\int f\,d\pi_n(p_n(x))\,dP(x)
$$

for every measurable set $A\subseteq X^{(n)}$. The function $x\mapsto\int f\,d\pi_n(p_n(x))$ is measurable with respect to $\mathcal{F}_n$
after a change on a null set of $\mathcal{F}_n$ ({prf:ref}`lem-integrals-against-a-kernel`(2)). So it is the conditional expectation. For
the last statement let $f(x)=1_B(x_{n+1})$. The integral of this function with respect to $\pi_n(v)$ is
$\pi_{n,n+1}(v)(X^{(n)}\times B)=\kappa_n(v)(B)$.
:::

(sec-it-markov-chains)=
## Markov chains

:::{prf:definition} Markov chain
:label: def-markov-chain

Let $X$ be a measurable space, and let $\kappa$ be a probability kernel from $X$ to $X$. A sequence $\xi_0,\xi_1,\dots$ of random
variables on one probability space with values in $X$ is a *Markov chain* with the *transition kernel* $\kappa$ if

$$
P(\xi_{n+1}\in B\mid\xi_0,\dots,\xi_n)=\kappa(\xi_n)(B)\quad\text{almost surely}
$$

for every $n\geq0$ and every measurable set $B\subseteq X$. The distribution of $\xi_0$ is the *initial distribution* of the chain.
:::

:::{prf:corollary} Existence of Markov chains
:label: cor-existence-of-markov-chains

Let $\kappa$ be a probability kernel from $X$ to $X$, and let $\mu$ be a probability measure on $X$. There is a Markov chain with the
transition kernel $\kappa$ and the initial distribution $\mu$. The distribution $P_\mu$ of the sequence $(\xi_0,\xi_1,\dots)$ on the space
$X^{\mathbb{N}}$ of all sequences in $X$ is determined by $\mu$ and $\kappa$, and $\xi_n$ has the distribution $\kappa^n\bullet\mu$. If
$P_x$ is the distribution for the initial distribution $\delta_x$, then $x\mapsto P_x$ is a probability kernel, and
$P_\mu=\int P_x\,d\mu(x)$.
:::

:::{prf:proof}
Let $X_i=X$ for every $i$, and let $\kappa_n(x_0,\dots,x_n)=\kappa(x_n)$. The coordinates $\xi_i(x)=x_i$ on the space $X^{(\infty)}$ with
the measure $\pi_0\bullet\mu$ of {prf:ref}`cor-random-sequence-from-kernels` have the required properties by
{prf:ref}`prop-conditional-expectations-of-trajectories`. Conversely, let $\xi_0,\xi_1,\dots$ be a Markov chain as in the claim,
and let $Q_n$ be the distribution of $(\xi_0,\dots,\xi_n)$. Then $Q_{n+1}(A\times B)=\int_A\kappa(x_n)(B)\,dQ_n(x_0,\dots,x_n)$, and so
$Q_{n+1}=Q_n\otimes\kappa_n$. Since $Q_0=\mu$, the measures $Q_n$ are the images of $\pi_0\bullet\mu$, and so the distribution of the
sequence is $\pi_0\bullet\mu$. In particular $P_x=\pi_0(x)$. The distribution of $\xi_{n+1}$ is $\int\kappa(x_n)\,dQ_n(x_0,\dots,x_n)$. If
$\xi_n$ has the distribution $\kappa^n\bullet\mu$, then this is $\kappa\bullet(\kappa^n\bullet\mu)=\kappa^{n+1}\bullet\mu$.
:::

:::{prf:theorem} Markov property
:label: thm-markov-property

Let $\xi_0,\xi_1,\dots$ be a Markov chain with the transition kernel $\kappa$, and let $n\geq0$.

1. For every measurable set $D\subseteq X^{\mathbb{N}}$

   $$
   P\big((\xi_n,\xi_{n+1},\dots)\in D\bigm|\xi_0,\dots,\xi_n\big)=P_{\xi_n}(D)\quad\text{almost surely}.
   $$

1. The past $(\xi_0,\dots,\xi_n)$ and the future $(\xi_n,\xi_{n+1},\dots)$ are conditionally independent given $\xi_n$.
:::

:::{prf:proof}
(1) By {prf:ref}`cor-existence-of-markov-chains` we may assume that the $\xi_i$ are the coordinates on $X^{(\infty)}$ with the
measure $\pi_0\bullet\mu$. By {prf:ref}`prop-conditional-expectations-of-trajectories` the conditional probability is
$\pi_n(\xi_0,\dots,\xi_n)(\{x:(x_n,x_{n+1},\dots)\in D\})$. For given points $x_0,\dots,x_n$ let $Q$ be the image of the measure
$\pi_n(x_0,\dots,x_n)$ under the map $x\mapsto(x_n,x_{n+1},\dots)$. By {prf:ref}`prop-kernels-of-finite-trajectories`(1), for all
$k\geq0$ and measurable sets $A_0,\dots,A_k\subseteq X$, the number $Q(A_0\times\dots\times A_k\times X\times\cdots)$ is

$$
1_{A_0}(x_n)\int_{A_1}\dots\int_{A_k}d\kappa(y_{k-1})(y_k)\dots d\kappa(x_n)(y_1).
$$

This is also the value of $P_{x_n}$. So $Q=P_{x_n}$ ({prf:ref}`thm-uniqueness-of-measures`).

(2) By (1) the conditional probability of an event $\{(\xi_n,\xi_{n+1},\dots)\in D\}$ given $\xi_0,\dots,\xi_n$ is measurable with respect
to $\sigma(\xi_n)$. So it is also the conditional probability given $\xi_n$, and the claim follows from
{prf:ref}`thm-conditional-independence-criterion`.
:::

(sec-it-projective-sequences)=
## Projective sequences of measures

:::{prf:corollary} Projective sequences on standard Borel spaces
:label: cor-projective-sequences-on-standard-borel-spaces

Let $X_1,X_2,\dots$ be standard Borel spaces, while $X_0$ is arbitrary. For every $n\geq0$ let $Q_n$ be a probability measure on $X^{(n)}$
such that $Q_n$ is the image of $Q_{n+1}$ under $p_n\colon X^{(n+1)}\to X^{(n)}$. Then there is exactly one probability measure $P$ on
$X^{(\infty)}$ such that, for every $n\geq0$, the image of $P$ under $p_n$ is $Q_n$.
:::

:::{prf:proof}
By {prf:ref}`thm-existence-of-disintegrations`(1) the measure $Q_{n+1}$ on $X^{(n)}\times X_{n+1}$ has a disintegration over $X^{(n)}$.
This is a probability kernel $\kappa_n$ from $X^{(n)}$ to $X_{n+1}$ with $Q_{n+1}=Q_n\otimes\kappa_n$. Hence
$Q_n=Q_0\otimes\kappa_0\otimes\dots\otimes\kappa_{n-1}$ for every $n$, and the claim is {prf:ref}`cor-random-sequence-from-kernels`.
:::

% history

Łomnicki and Ulam constructed in 1934 the product of a sequence of arbitrary probability spaces (Théorème 2,
p. 252 of {cite}`LomnickiUlam1934`). Kallenberg writes that this was extended by Ionescu Tulcea to sequences of conditional distributions
(p. 859 of {cite}`Kallenberg2021`), in a note of 1949 {cite:p}`IonescuTulcea1949` that we have not read for this page. Kallenberg also reports
that Daniell's theorem on sequences of random elements of a Borel space, published from 1918 to 1920, came first, and that Markov
indicated in 1906 the interpretation of the Markov property as a conditional independence (p. 859 of {cite}`Kallenberg2021`).

The text follows the proof in Kallenberg's book (Theorem 8.24, pp. 180–181 of {cite}`Kallenberg2021`) and Marion's description of the
formalisation in Mathlib {cite:p}`Marion2025IonescuTulcea`. The statements on Markov chains follow Meyn and Tweedie
(Section 3.4 of {cite}`MeynTweedie1993`) and Kallenberg (Chapter 11 of {cite}`Kallenberg2021`).

% formalisation-note

The formalisation links on this page point to Mathlib, to the directory `Mathlib/Probability/Kernel/IonescuTulcea`: the files
`PartialTraj.lean` and `Traj.lean` (by Etienne Marion).
