(sec-random-littlewood-polynomials)=
# Irreducibility of random Littlewood polynomials

A random monic Littlewood polynomial has independent fair signs as its coefficients below the leading term. How often does it factor over the rationals? The answer depends on the number of coefficients. For instance, a linear factor forces the polynomial to vanish at $1$ or $-1$, and an odd number of signs cannot sum to zero.

This page contains the exponential estimate for ambiguity of autocorrelations ({prf:ref}`thm-littlewood-competitor` and {prf:ref}`cor-littlewood-autocorrelation`), the irreducibility estimate after removing cyclotomic factors ({prf:ref}`thm-littlewood-noncyclotomic`), and the asymptotics of the probability of reducibility ({prf:ref}`thm-littlewood-asymptotics`).

:::{prf:definition} Monic Littlewood law
:label: def-littlewood-law

For $n\ge0$, let $P_n=x^n+\sum_{j=0}^{n-1}p_j x^j$, where the $p_j$ are independent and uniform on $\{-1,1\}$. Write $N=n+1$ and $r_n=\mathbb P(P_n\text{ is reducible over }\mathbb Q)$ for $n\ge1$. For events invariant under overall sign, one can equally take all $N$ coefficients to be independent fair signs. Indeed, multiplying by the leading sign maps exactly two equiprobable words to each monic polynomial.
:::

(sec-littlewood-reversing-factors)=
## Reversing factors

:::{prf:lemma} Fixed divisors and sparse multiples
:label: lem-littlewood-sparse

A fixed monic integral polynomial of degree $h$ divides $P_n$ with probability at most $2^{-h}$. There are absolute constants $\sigma,c>0$ such that the probability that some monic divisor of $P_n$ of degree at least $n/2$ divides a nonzero $D\in\mathbb Z[x]$ of degree at most $n$ with at most $\sigma n$ nonzero coefficients and $\|D\|_2\le2\sqrt{n+1}$ is $O(e^{-cn})$. Here $\|\cdot\|_2$ is the Euclidean norm of the coefficients.
:::

:::{prf:proof}
For $h\le n$, fixing the terms of degree at least $h$ leaves at most one possible remainder of degree below $h$ that completes the polynomial to a multiple. For $h>n$ divisibility is impossible.

Uniformly in $D$ with the given degree and norm bounds, the number of monic integral divisors is $\exp(o(n))$. To see this, write $D=a\prod_j(x-z_j)$ and set $M(D)=|a|\prod_j\max(1,|z_j|)$. Replacing the factors with $|z_j|>1$ by $1-\overline{z_j}x$ preserves the modulus on the unit circle. The new polynomial has leading coefficient of modulus $M(D)$, bounded by the maximum modulus there by integrating against the corresponding exponential. Hence $M(D)\le\sqrt{n+1}\|D\|_2\le2(n+1)$. The quantity $M$ is multiplicative and at least one for nonzero integral polynomials.

Fix an integer $b\ge1$. At most $n/b$ monic irreducible factors have degree exceeding $b$, and at most $\log_2(2(n+1))$ have $M>2$, counting repetitions. All remaining monic factors of degree at most $b$ with $M\le2$ belong to a fixed finite set, since expanding the product bounds each coefficient by $2^{b+1}$. Each can occur with multiplicity at most $n$. Thus the number of monic divisors is bounded by $2^{n/b+O(\log n)}(n+1)^{O_b(1)}$, by unique factorisation over $\mathbb Q$ and {prf:ref}`lem-littlewood-monic-factors`. Letting $b$ tend to infinity proves the assertion.

If $D$ has $s$ nonzero coefficients, their absolute values sum to at most $2\sqrt{(n+1)s}$. Choosing positions, signs, and positive magnitudes gives at most

$$
 \binom{n+1}{s}2^s\binom{\lfloor2\sqrt{(n+1)s}\rfloor}{s}
$$

possibilities, using the successive partial sums for the last choice. Summed over $1\le s\le\sigma n$ this is at most $\exp(O(\sigma\log(1/\sigma))n+o(n))$ for small fixed $\sigma$, by $\binom{m}{s}\le(em/s)^s$ from the binomial expansion of $(1+s/m)^m$. Choose $\sigma$ so that the exponential rate is below $(\log 2)/2$. A union bound over the divisors, each costing at most $2^{-n/2}$ in probability, finishes the proof.
:::

:::{prf:theorem} Integral competitors
:label: thm-littlewood-competitor

There are absolute $c,C>0$ such that, for every $n\ge0$, the probability that there exists a monic $Q\in\mathbb Z[x]$ of degree $n$ satisfying

$$
 QQ^*=P_nP_n^*,\qquad Q\notin\{P_n,P_n^\dagger\}
$$

is at most $Ce^{-cn}$.
:::

:::{prf:proof}
By {prf:ref}`prop-littlewood-reciprocal-product` write $P=P_n=AB$ and $Q=AB^\dagger$ with $1\le d=\deg A\le e=\deg B$, interchanging factors and replacing $Q$ by $Q^\dagger$ if necessary. Fix the reductions $a,b$ of $A,B$ modulo two. Their product is $J=1+x+\cdots+x^n$. There are $\exp(o(n))$ choices for $a$. Indeed, for any fixed $k$, the finitely many irreducibles of degree at most $k$ give at most $(n+1)^{O_k(1)}$ choices of multiplicities. Larger factors give at most $2^{n/k}$ choices. Let $k$ grow after taking the exponential rate.

Choose monic lifts of $a,b$ modulo four independently and uniformly. Each of the $2^n$ pairs specifies a unique $P$ by decoding each odd residue of the product as a sign. Every genuine factorisation occurs among these lifts, so an upper bound on the fraction of admissible lifts is an upper bound on the fraction of polynomials they give.

Let $E$ count the zero coefficients of $ab^*$ in degrees $0,\ldots,n$. For a genuine factorisation, these positions give the even coefficients of $Q$. By {prf:ref}`lem-littlewood-correlation` we have $\|Q\|_2^2=n+1$. The odd coefficients use at least $n+1-E$ of this total, so at most $E/4$ coefficients are two modulo four, and at most $9E/8$ coefficients are outside $\{-1,1\}$, since each exceptional odd coefficient costs at least eight extra.

First suppose $E\ge\delta n$, where $\delta>0$ is fixed. Monic reversal permutes the lifts onto those of $b^*$. Hence, after subtracting a fixed lift and dividing by two, the random coefficients of $Q$ modulo four are uniform on a translate of the image over $\mathbb F_2$ of

$$
 (u,v)\longmapsto b^*u+av,\qquad \deg u<d,\quad\deg v<e .
$$

For $g=\gcd(a,b^*)$ of degree $t$, the kernel consists of $(a/g,b^*/g)$ times polynomials of degree below $t$. Thus the image is all multiples of $g$ of degree below $n$. Since $g$ starts and ends with one, projection onto either the first or the last $n-t$ coordinates is bijective by triangularity. As $t\le n/2$, split the $n$ coordinates below the leading term into two disjoint blocks each covered by one projection. In each block the count of coefficients equal to two modulo four is binomial with success probability $1/2$ on the even positions. If their total is at most $E/4$, one block falls below its mean by at least $E/8$. {prf:ref}`thm-hoeffding-inequality` bounds this probability by $2e^{-E/32}$, without requiring independence between the blocks.

Now let $E<\delta n$. Prescribe the exceptional set $T$ of at most $\eta n$ positions, $\eta=9\delta/8$, and their residues modulo eight. Include every even position. There are at most $\sum_{j\le\eta n}\binom{n+1}j8^j$ prescriptions, with exponential rate tending to zero as $\eta$ decreases to zero. Decode $Q$ by this prescription on $T$ and as signs elsewhere. Condition also on the two constant signs of the factors. Write $F_L=F(0)F$ and $F_H=F^*$, and use $[F]_j$ for the coefficient of degree $j$. For any genuine factorisation,

$$
 (P_L,P_H,Q_L,Q_H)=(A_LB_L,A_HB_H,A_LB_H,A_HB_L).
$$

Since $P_LP_H=Q_LQ_H$ and all four constant terms are one, the value modulo eight of

$$
 [P_L]_j+[P_H]_j-[Q_L]_j-[Q_H]_j
$$

is prescribed by earlier coefficients at every step $j\ge1$. We test this condition only if neither $j$ nor $n-j$ is in $T$.

For $d\ge\alpha n$, expose both ends of both factors up to $m=\lfloor(d-1)/2\rfloor$. At step $j$ the four fresh independent bits affect the four sign bits by the linear map

$$
 (u,v,w,z)\longmapsto(u+w,v+z,u+z,v+w).
$$

Its image is the even parity subspace. The signs are therefore uniform on a parity class. In the even class the displayed difference takes residues $0,4$ with multiplicities six and two, and in the odd class the residues $2,-2$ each occur four times. Each test succeeds with conditional probability at most $3/4$, giving at most $(3/4)^{m-|T|}$ for all tests.

For $d<\alpha n$, fix all of $A$ modulo four and expose both ends of $B$ up to $m=\lfloor(e-1)/2\rfloor$. The two new bits flip respectively the pairs $([P_L]_j,[Q_H]_j)$ and $([P_H]_j,[Q_L]_j)$. Whether either pair is unequal is thus decided before the step. At a tested step where this happens, flipping a suitable bit changes the difference by four modulo eight. The test succeeds with conditional probability at most $1/2$. The probability of passing all tests with at least $r=\lceil\tau n\rceil$ such steps is at most $2^{-r}$. Indeed, the indicator of success so far, multiplied by two for each such step so far, has conditional expectation at most its preceding value.

Otherwise a genuine competitor agrees with $P^\dagger$ in both positions at every tested step with two equal pairs. Thus $D=Q-P^\dagger=(A-A^\dagger)B^\dagger$ is nonzero with at most $n+1-2m+2|T|+2r\le(\alpha+2\eta+2\tau)n+5$ nonzero coefficients and norm at most $2\sqrt{n+1}$. Its reversal in degree $n$ is divisible by $B$, even if the actual degree of $D$ is smaller. Choose $\alpha,\tau>0$ with $\alpha+2\tau<\sigma/2$ in {prf:ref}`lem-littlewood-sparse`. Choose $\delta$ so small that $\alpha+2\eta+2\tau<\sigma$ and the prescription rate is below both $(\alpha/2-\eta)\log(4/3)$ and $\tau\log 2$. The sparse case is covered by that lemma. All other bounds remain exponentially small after summing over prescriptions where used and over binary factorisations. Enlarging $C$ covers the finitely many small degrees.
:::

:::{prf:corollary} Recovery of sign sequences
:label: cor-littlewood-autocorrelation

For $n+1$ independent fair signs, except with probability at most $Ce^{-cn}$ for absolute $c,C>0$, every integer sequence of length $n+1$ with the same aperiodic autocorrelations at all lags $0,\ldots,n$ is the original sequence up to overall sign and reversal.
:::

:::{prf:proof}
The last lag forces both endpoints of any integer competitor to be signs. Normalise both leading signs to one. The first polynomial now has the law of {prf:ref}`def-littlewood-law`, and the two reciprocal products agree by {prf:ref}`lem-littlewood-correlation`. Apply {prf:ref}`thm-littlewood-competitor` and undo the normalisations.
:::

(sec-littlewood-noncyclotomic)=
## The noncyclotomic part

:::{prf:lemma} Separation in one residue class
:label: lem-littlewood-separation

For all sufficiently large $n$, put $T=(\log n)^4$. For each monic irreducible noncyclotomic $F\in\mathbb Z[x]$ of degree at most $n$, other than $x$, there is a prime $T<q\le2T$ such that $F$ divides no nonzero polynomial of degree at most $n$ with coefficients in $\{-1,0,1\}$ supported on a single residue class modulo $q$.
:::

We use this separation estimate without proof. Its role is to leave at most one choice of a collection of random signs once the others are fixed.

:::{prf:theorem} The noncyclotomic part and the cyclotomic tail
:label: thm-littlewood-noncyclotomic

Let $C_n=C(P_n)$. There are absolute $c,C>0$ such that for $n\ge2$,

$$
 \mathbb P(P_n/C_n\text{ is not irreducible over }\mathbb Q)
 \le C\exp\left(-\frac{cn}{(\log n)^4}\right).
$$

For all integers $1\le L\le n$ we also have $\mathbb P(\deg C_n\ge L)\le Ce^{-cL}$.
:::

:::{prf:proof}
For fixed $b$ there are finitely many cyclotomic polynomials of degree at most $b$ by {prf:ref}`lem-littlewood-order-degree`. More precisely, for products of degree $h$ take $b=\lfloor h^{1/3}\rfloor$. The $O(b^2)$ small factors each admit at most $h+1$ multiplicities, and the remaining at most $h/b$ factors are chosen from at most $2h^2$ possibilities each. This gives $\exp(o(h))$ products. By {prf:ref}`lem-littlewood-sparse`, summing $2^{-h}\exp(o(h))$ for $h\ge L$ proves the second estimate.

Write $P=P_n$, $s=P(0)$, and $S=P+P^\dagger$. A reciprocal divisor of $P$ divides $S$, whose leading coefficient is two. Conditional on $s$, the disjoint pairs $(p_i,p_{n-i})$ for $1\le i<n/2$ have independent fair indicators of $p_i+sp_{n-i}=0$. After fixing $S$ too, each pair for which that sum vanishes retains two equiprobable choices, independently of the other pairs.

For each prime $q$ in {prf:ref}`lem-littlewood-separation`, there are at least $n/(8T)$ such indices $i$ with $2i\equiv n\bmod q$ for large $n$, since these form one residue class. By {prf:ref}`thm-hoeffding-inequality` and a union bound over at most $2T$ primes, except with probability $O(e^{-cn/T})$, every prime in that interval retains at least $n/(32T)$ two-choice pairs among its indices. This event is decided by $s,S$.

For each of the at most $n$ monic irreducible noncyclotomic factors $F$ of $S$ that can divide $P$, choose the corresponding $q$. Fix all other signs. Two different assignments of the retained pairs giving $F\mid P$ would yield, on subtracting and dividing by two, a forbidden nonzero polynomial in {prf:ref}`lem-littlewood-separation`, since both positions lie in the same residue class. Thus the conditional probability is at most $2^{-n/(32T)}$ per factor. Summing and reducing $c$ shows that, except with probability $O(e^{-cn/T})$, no reciprocal divisor of $P$ has a noncyclotomic factor.

If $P/C_n=AB$ with monic factors of positive degree, integral by {prf:ref}`lem-littlewood-monic-factors`, then on this last event neither $A$ nor $C_nB$ is reciprocal. {prf:ref}`prop-littlewood-reciprocal-product` gives a nontrivial competitor, covered by {prf:ref}`thm-littlewood-competitor`. The case $P/C_n=1$ is covered by the tail estimate with $L=n$. Adjusting the constants gives both bounds with the same $c,C$.
:::

(sec-littlewood-counting)=
## Counting cyclotomic factors

:::{prf:lemma} Coincidences of sign sums
:label: lem-littlewood-collision

For fixed $l\ge2$, the probability that $l$ independent sums of $m$ independent fair signs are all equal is

$$
 \frac{1}{\sqrt l}\left(\frac{2}{\pi m}\right)^{(l-1)/2}(1+O_l(m^{-1})).
$$
:::

:::{prf:proof}
Replace each sum by the count of positive signs and put $d=l-1$. Integrating the characteristic function of the differences from the last count over $[-\pi,\pi]^d$ with normalised Lebesgue measure selects exactly the event that the differences vanish, since nonconstant integer exponentials integrate to zero. Independence makes the integrand

$$
 \left(\cos\left(\tfrac12\sum_j t_j\right)\prod_j\cos(t_j/2)\right)^m .
$$

Outside a fixed small ball about zero the modulus of the base has maximum strictly below one. Inside, its logarithm is $-Q(t)/8+O_l(|t|^4)$ for $Q(t)=|t|^2+(\sum_j t_j)^2$, by Taylor expansion. Shrink the ball so that the remainder is at most $|t|^2/16$ in modulus. The mean value theorem bounds the error from replacing the integrand by $e^{-mQ(t)/8}$ by $O_l(m|t|^4 e^{-m|t|^2/16})$, whose integral is $O_l(m^{-1-d/2})$ by scaling. Extending the Gaussian to all of $\mathbb R^d$ costs exponentially little. Its quadratic form has eigenvalue $l$ in the all-ones direction and one on the orthogonal complement. Thus the normalised integral is $(2\pi)^{-d}(8\pi/m)^{d/2}/\sqrt l$ by {prf:ref}`lem-fourier-gaussian` at zero.
:::

:::{prf:lemma} Large orders and intersections
:label: lem-littlewood-truncation

For fixed $r\ge1$ the probability that some $\Phi_k$ of degree at least $r$ divides $P_n$ is $O_r(N^{-r/2})$. For a fixed product $F$ of distinct cyclotomic polynomials of total degree $h$, the probability that $F\mid P_n$ is $O_F(N^{-h/2})$.
:::

:::{prf:proof}
Randomise the leading sign. If $F\mid x^k-1$, reduce modulo $x^k-1$. The resulting $k$ coefficients are independent sums over residue classes. For $k\le N/2$ every atom has mass at most $A\sqrt{k/N}$ for an absolute $A$. Indeed the central binomial mass for $2m$ signs equals the coincidence probability for two sums of $m$ signs by symmetry, so apply {prf:ref}`lem-littlewood-collision`. Adding one sign cannot increase the maximum mass. After fixing the coefficients of indices at least $h$, divisibility determines the lower $h$. This gives the bound $(A\sqrt{k/N})^h$. Taking $k$ the least common multiple of the orders proves the intersection estimate.

For a single factor of degree $h$ we may take $k\le2h^2$ by {prf:ref}`lem-littlewood-order-degree`. Degrees at least $B\log N$ contribute $O_r(N^{-r/2})$ by {prf:ref}`thm-littlewood-noncyclotomic` for sufficiently large fixed $B$. Between $r+1$ and $B\log N$ there are $O_r((\log N)^2)$ possible orders, each costing at most $(A\sqrt{2}B\log N/\sqrt N)^{r+1}$ for large $N$. The finitely many orders giving degree $r$ are covered by the fixed factor estimate.
:::

:::{prf:theorem} Reducibility of a random Littlewood polynomial
:label: thm-littlewood-asymptotics

With $N=n+1$, as $n\to\infty$,

$$
 r_n=2\sqrt{\frac{2}{\pi N}}\,\mathbf{1}_{2\mid N}
       +\frac{4\sqrt3}{\pi N}\,\mathbf{1}_{3\mid N}+O(N^{-3/2}).
$$

For odd $N$ the error is $O(N^{-2})$. For each fixed odd prime $\ell$, along odd $N$ with least prime divisor $\ell$,

$$
 r_{N-1}\sim\frac{2}{\sqrt\ell}\left(\frac{2\ell}{\pi N}\right)^{(\ell-1)/2}.
$$
:::

:::{prf:proof}
By {prf:ref}`thm-littlewood-noncyclotomic`, up to an error smaller than any fixed inverse power of $N$, reducibility is the occurrence of some cyclotomic factor. Indeed, reducibility without such a factor forces the first exceptional event, and a cyclotomic polynomial of degree $n$ is covered by the second estimate with $L=n$.

Use independent signs throughout. For even $N$, each of $\Phi_1,\Phi_2$ divides with probability $2^{-N}\binom{N}{N/2}=\sqrt{2/(\pi N)}+O(N^{-3/2})$ by {prf:ref}`lem-littlewood-collision` with $l=2$ and $m=N/2$. For odd $N$ both events are impossible. Their intersection requires the even and odd index sums to vanish separately. This has exactly the probability of divisibility by $\Phi_4=x^2+1$, since evaluation at $i$ merely alternates the signs in each of these sums. Thus its subtraction cancels the contribution of $\Phi_4$.

For an odd prime $\ell$, reducing modulo two shows that $\Phi_\ell$ can divide only if $\ell\mid N$. Indeed $P_n$ reduces to $(x^N-1)/(x-1)$ and the roots of $\Phi_\ell$ in characteristic two have order $\ell$. When $N=\ell m$, reducing modulo $x^\ell-1$ gives $\ell$ independent sums of $m$ signs. Divisibility by $1+x+\cdots+x^{\ell-1}$ says precisely that these sums coincide. The substitution $x\mapsto-x$ gives the same probability for $\Phi_{2\ell}$. With $\ell=3$ each contributes $2\sqrt3/(\pi N)+O(N^{-2})$ by {prf:ref}`lem-littlewood-collision`.

By {prf:ref}`lem-littlewood-order-degree` the remaining factors have degree at least four. All other intersections among the five small factors have total degree at least three, and at least four when $N$ is odd, since then the linear factors are absent. {prf:ref}`lem-littlewood-truncation` gives the stated errors.

Finally, for odd $N$ the reduction of $P_n$ is squarefree and has no root at one. For odd $u$ the reductions of $\Phi_u$ and $\Phi_{2u}$ coincide, and for $a\ge1$ that of $\Phi_{2^au}$ is their $2^{a-1}$st power, since $\Phi_{2^au}(x)=\Phi_{2u}(x^{2^{a-1}})$ by the orders of the roots. The roots of the reduction of $\Phi_u$ have order $u$, by factoring the squarefree polynomial $x^u-1$ as in {prf:ref}`thm-littlewood-cyclotomic-polynomials`. Thus only $u,2u$ with $u>1$ dividing $N$ can occur. By {prf:ref}`prop-totient-values`, the minimum degree $\ell-1$ occurs precisely for $u=\ell$. Every other degree is at least $\ell+1$. By {prf:ref}`lem-littlewood-truncation` these other factors cost $O_\ell(N^{-(\ell+1)/2})$ in total, and the two minimal events intersect with probability $O_\ell(N^{-(\ell-1)})$. Adding their two coincidence probabilities gives the equivalent.
:::

:::{prf:corollary} Irreducibility in the limit
:label: cor-littlewood-irreducibility

The probability that $P_n$ is irreducible over $\mathbb Q$ tends to one along the full sequence of degrees.
:::

:::{prf:proof}
Both displayed terms and the error in the expansion of {prf:ref}`thm-littlewood-asymptotics` tend to zero.
:::

% history

Katz, Rahman, and Ward asked whether the proportion of sign sequences admitting a second sign sequence with the same autocorrelations, apart from the trivial symmetries, tends to zero (Open Problem 1.8 of {cite}`KatzRahmanWard2025`). {prf:ref}`cor-littlewood-autocorrelation` gives exponential decay even for integer competitors.

The estimates and their application to irreducibility follow the unrefereed 2026 preprint of Blanchi (Theorems 1.1 and 1.3 and Corollary 1.2 of {cite}`BlanchiLittlewood2026`). It adapts arguments of Kogler for binary polynomials and uses the separation estimate of his preprint (Lemma 3.3 of {cite}`Kogler2026`). Blanchi reports that AI systems developed and reviewed the mathematics under his direction, without human review. The exposition is by LogicArtificialis.

% formalisation-note

In the Lean development accompanying the preprint, the namespace `Littlewood` contains the proofs for the [noncyclotomic part and cyclotomic tail](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/littlewood/Solution.lean#L41-L68), the [irreducibility limit](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/littlewood/Solution.lean#L70-L74), the [three asymptotic estimates](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/littlewood/Solution.lean#L76-L96), the [reciprocal product](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/littlewood/Solution.lean#L98-L108), and [autocorrelation](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/littlewood/Solution.lean#L110-L126). The [separation lemma](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/littlewood/AiMath/LittlewoodTernarySeparation.lean#L72) and [coincidence estimate](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/littlewood/AiMath/LittlewoodCollisionRelativeError.lean#L12) have separate proofs. The [statement map](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/littlewood/STATEMENTS.md) distinguishes these results from intermediate bounds.
