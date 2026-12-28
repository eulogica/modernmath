(sec-quantum-query-complexity)=
# Quantum query complexity at small error

How many quantum queries suffice to compute any one Boolean function to a prescribed accuracy?
At a fixed error below one tenth, the answer exceeds half the number of input bits by
an amount of the order of the square root of that number. {prf:ref}`thm-small-error-query-threshold`
also allows the error to decrease with the input length.

The comparison turns on the fraction of Walsh characters omitted at a given degree.
For parallel queries the worst error is asymptotically half this fraction when the
fraction is small ({prf:ref}`thm-parallel-query-limit`). For the relaxation by
sums of squares the error has the order of its square ({prf:ref}`thm-query-sos-error`).
The difference persists even for a single missing character
({prf:ref}`prop-one-missing-character`).

We use the models of [](#sec-quantum-query-models). Thus $n\ge1$,
$X=\{0,1\}^n$, $N=2^n$, $q\ge0$ is an integer, $P$ projects onto Walsh
degrees at most $q$, and $R=I-P$. Their diagonal entries are respectively
$\alpha$ and $\gamma=\Pr\{\operatorname{Bin}(n,1/2)>q\}=1-\alpha$.
Logarithms are natural unless a base is given.

(sec-query-projection-bounds)=
## Bounds from projections

We use three estimates from matrix theory. We give them here without proof.

:::{prf:lemma} Selection and signing for projections
:label: lem-query-projection-inputs

Let $D$ be a real orthogonal projection of size $m\ge1$ with constant diagonal
$d>0$. There is an index set $A$ of size at least $\lfloor md/4\rfloor$
with $D[A]\ge(d/4)I$ in the order of quadratic forms.

For every set $A$ there is a distribution on vectors $z$ equal to $\pm1$ on $A$
and zero elsewhere such that $\mathbb E|(Dz)_i|^2\le d^2$ at every coordinate.

If instead the diagonal is bounded above by $\theta\ge0$, there is a set of
at least $m/2$ indices on which the compression of the projection has norm at
most $(1/\sqrt2+\sqrt\theta)^2$.
:::

:::{prf:theorem} Worst error for sums of squares
:label: thm-query-sos-error

For the cone $\mathcal C$ of {prf:ref}`def-query-sos`,
$$
 E^{\mathrm{SOS}}(n,q)=
 \max_{\|\lambda\|_1=1,\ P\operatorname{diag}(\lambda)P\ge0}
 \sum_{x\in X}\max(0,-\lambda_x),
$$
where $\lambda$ is real. Moreover
$$
 \frac{\gamma^2}{32}\le E^{\mathrm{SOS}}(n,q)
 \le\min\left\{\frac12,\frac{\gamma^2}{\gamma^2+\alpha^2}\right\}.
$$
:::

:::{prf:proof}
The cone consists of the diagonals of positive semidefinite matrices $K=PKP$,
by writing $K$ as a sum of outer products. It is closed since bounded diagonals
bound the trace and hence the norm, allowing passage to a convergent subsequence.
Testing on a single square gives exactly the displayed matrix condition for the
dual cone. The normalised dual is compact and contains the uniform distribution.

Let $d$ be the maximum in the formula. Since $1\in\mathcal C$, we have $d\le1/2$.
For a maximiser $\lambda$, the indicator of its negative set pairs with $\lambda$
to give $-d$. Changing that indicator by at most $e$ changes the pairing by at
most $e$, so approximation by $\mathcal C$ costs at least $d$.
Conversely any vector in $[d,1-d]^X$ pairs with a normalised dual vector of
negative mass $L$ to give at least $d(1-L)-(1-d)L=d-L\ge0$. Separation
({prf:ref}`thm-separation`) puts this box inside the cone. It contains
$d+(1-2d)f$ and its complement for every $f$, proving equality.

Suppose $\gamma>0$. Choose a random signing of the negative set of $\lambda$
as in {prf:ref}`lem-query-projection-inputs` with $D=R$.
Off that set $\mathbb E|(Pz)_x|^2\le\gamma^2$. On it the reverse triangle
inequality in $L^2$ gives $\mathbb E|(Pz)_x|^2\ge(1-\gamma)^2$.
Testing on the square of $Pz$ and averaging yields
$0\le\gamma^2(1-d)-\alpha^2d$.

If $N\gamma\ge4$, the same lemma gives a set of density at least $\gamma/8$
on which $P$ compresses to norm at most $1-\gamma/4$.
{prf:ref}`lem-query-compression` gives at least $\gamma^2/32$ since the
denominator there is at most one. For $0<N\gamma<4$ a singleton gives at
least $\gamma/N>\gamma^2/4$. For $\gamma=0$, $P=I$ and every nonnegative
function is a square.
:::

:::{prf:theorem} Uniform small-error threshold
:label: thm-small-error-query-threshold

Let $M(n,\varepsilon)$ be the least $q$ with $E(n,q)\le\varepsilon$.
For each fixed $0<\varepsilon_0<1/10$ and all sufficiently large $n$,
uniformly for $0<\varepsilon\le\varepsilon_0$,
$$
 M(n,\varepsilon)=\frac n2+
 \Theta_{\varepsilon_0}\left(\min\{n,\sqrt{n\log(1/\varepsilon)}\}\right).
$$
:::

:::{prf:proof}
The relaxed lower bound and interrogation give
$\gamma^2/32\le E(n,q)\le\gamma$. Put $L=\log(1/\varepsilon)$.
By {prf:ref}`thm-hoeffding-inequality` it suffices to take
$\min\{n,\lceil n/2+\sqrt{nL/2}\rceil\}$ queries.

For the converse, set $I(s)=s\log(2s)+(1-s)\log(2(1-s))$ for $0<s<1$.
For $n/2\le q\le5n/8$ change the success probability to
$p=(q+1)/n+1/\sqrt n$. For large $n$ this is at most $3/4$.
By {prf:ref}`thm-chebyshev-inequality` the event $|Z-np|\le\sqrt n$
has probability at least $3/4$ under the new law. It implies $Z>q$.
The ratio of the original probability of $Z=j$ to the new one is
$\exp(-nI(p)-(j-np)\log(p/(1-p)))$, whence
$$
 \gamma\ge\frac34\exp\left(-nI(p)-\sqrt n\log\frac p{1-p}\right).
$$
Since $I(1/2)=I'(1/2)=0$ and $I''$ is bounded on $[1/2,3/4]$,
$-\log\gamma\le K(1+(q-n/2)^2/n)$ with an absolute $K$.
At $q=\lfloor n/2+c\min\{n,\sqrt{nL}\}\rfloor$, choose $0<c<1/8$
with $2Kc^2<1/2$. Then $\gamma^2/32>e^{-L}$ for all sufficiently large $L$.

To handle bounded $L$, take $q=\lfloor n/2+b\sqrt n\rfloor$ with $b>0$.
On the even-parity half $H$ of $X$, complementary characters agree. Their
normalised restrictions, one per pair, are orthonormal since
$\mathbf{1}_H=(1+\chi_{\{1,\ldots,n\}})/2$. Every pair contributes at least once.
Thus $P[H]=(I+D)/2$ where $D$ projects onto the doubly represented directions,
with diagonal $\theta=2\alpha-1$. {prf:ref}`lem-query-projection-inputs`
gives a set of density at least $1/4$ in $X$ on which the norm of the
compression of $P$ is at most
$\beta=(1+(1/\sqrt2+\sqrt\theta)^2)/2$. For $\beta<1$,
{prf:ref}`lem-query-compression` gives $E(n,q)\ge(1-\beta)/(1+2\beta)$.
By {prf:ref}`cor-de-moivre-laplace`, $\theta\to2\Phi(2b)-1$ with
$\Phi$ the standard normal distribution function. As $b$ decreases to zero
the limiting lower bound tends to $1/10$. Choose $b$ small enough to exceed
$\varepsilon_0$. This gives the required lower bound throughout the bounded
range of $L$, decreasing its constant if necessary.
:::

(sec-parallel-query-bounds)=
## Parallel queries and random functions

:::{prf:proposition} A common state for all Boolean functions
:label: prop-parallel-query-upper

There is a single parallel state preparation, independent of $f$, with
measurements depending on $f$ that give worst-input error at most
$\min\{1/2,\gamma/(2\alpha)\}$ for every $f$.
:::

:::{prf:proof}
Use $Pe_x/\sqrt\alpha$ as in {prf:ref}`prop-cube-interrogation`.
Write $F(x)=(-1)^{f(x)}$ and let $A=PFP$ on $V$, viewing $F$ as a diagonal
matrix. For output sign $s=\pm1$ use the effect
$(I+sA)^2(2(I+A^2))^{-1}$. These positive operators sum to the identity.
When $s=F(x)$ we have $(I-sA)Pe_x=sPFRe_x$, so the error is at most
$\|PFRe_x\|^2/(2\alpha)\le\gamma/(2\alpha)$. We can also ignore the state
and toss a fair coin.
:::

:::{prf:lemma} Spectral condition for the parallel error
:label: lem-query-spectral-condition

For each $n$ let $f$ be a Boolean function on $X$. Set $F=(-1)^f$,
$\widehat F(S)=N^{-1}\sum_x F(x)\chi_S(x)$,
$U_{ST}=\widehat F(S\triangle T)$, and $K_{ST}=U_{ST}^2$.
Suppose $q<n$, $\gamma\to0$, and, with Euclidean norms,
$$
 \delta=1-\max_{z\ne0}\left|N^{-1}\sum_x F(x)F(x\oplus z)\right|>0,
 \qquad \tau=\frac{\|K\mathbf{1}_C\|}{\sqrt{|C|}}=o(\sqrt\delta).
$$
Then both $\bar e_q^{\mathrm{par}}(f)$ and $e_q^{\mathrm{par}}(f)$
are asymptotic to $\gamma/2$.
:::

:::{prf:proof}
In the normalised Walsh basis $U$ is multiplication by $F$, hence a symmetric
involution. For the parallel expansion of {prf:ref}`prop-query-amplitudes`,
let $u_S=\|v_S\|$, zero on $C$, and $D=\operatorname{diag}(u)$.
The difference of the two prior-weighted state matrices is
$N^{-1}\sum_x F(x)\psi_x\psi_x^*=DUD$ in the occupied directions.
The success probability minus the error is its trace pairing with the
difference of the two effects. This difference is a self-adjoint contraction.
In an eigenbasis of $DUD$ the maximum is the sum of absolute eigenvalues
$\|DUD\|_1$, attained by measuring the sign. Extend the sign to a real
orthogonal matrix $W$ on the kernel. By Cauchy–Schwarz,
$$
 \|DUD\|_1^2\le (u^TKu)\sum_{S,T}u_Su_TW_{ST}^2\le u^TKu,
$$
using $2u_Su_T\le u_S^2+u_T^2$ and orthogonality.

Choose optimising weights, which exist by compactness. By
{prf:ref}`prop-parallel-query-upper`, $u^TKu\ge1-O(\gamma)$.
The eigenvalues of the convolution $K$ at $z$ are precisely the displayed
autocorrelations, by expanding the squares and summing the characters.
The constant direction has eigenvalue one. Its inner product with $u$ is
$\sqrt\alpha\,u^Tu_0$ for $u_0=\mathbf{1}_B/\sqrt{|B|}$.
Thus $1-u^TKu\ge\delta(1-\alpha(u^Tu_0)^2)$, giving
$\|u-u_0\|=O(\sqrt{\gamma/\delta})$.

Write $J=U[B]$, $H=U[C]$, and $Y=U[B,C]$. The matrices $I-J^2=YY^*$
and $I-H^2=Y^*Y$ have the same nonzero eigenvalues with multiplicity.
Applying $t\mapsto1-\sqrt{1-t}$ and taking traces gives
$$
 \operatorname{tr}(I-|J|)=|C|-\operatorname{tr}|H|
 \ge |C|(1-\sqrt\tau).
$$
Indeed $\operatorname{tr}(H^2)=\mathbf{1}_C^TK\mathbf{1}_C\le|C|\tau$.
For $b_S=(I-|J|)_{SS}$, $S\in B$, the decomposition of $J$ into
positive and negative parts gives
$\|DUD\|_1\le\sum_{S\in B}u_S^2|J|_{SS}$ by the triangle inequality.
Since $0\le I-|J|\le YY^*$ we have $\|b\|\le\sqrt{|C|}\tau$.
Expanding the squares about $u_0$ and discarding the nonnegative quadratic
term gives
$$
 2\bar e_q^{\mathrm{par}}(f)\ge\sum_{S\in B}b_Su_S^2
 \ge\frac{|C|}{|B|}(1-\sqrt\tau)
 -\frac{2\|b\|\|u-u_0\|}{\sqrt{|B|}}.
$$
The last term is $o(\gamma)$. The upper bound for the worst input now gives both limits.
:::

:::{prf:theorem} Parallel and universal error
:label: thm-parallel-query-limit

Suppose $q=q(n)<n$ and $\gamma\to0$ as $n\to\infty$.
Then $E^{\mathrm{par}}(n,q)\sim\gamma/2$. For a uniformly random truth table
both $\bar e_q^{\mathrm{par}}(f)$ and $e_q^{\mathrm{par}}(f)$ divided by
$\gamma/2$ tend to one in probability. The optimal error over all inputs and
functions when only the measurement may depend on $f$ is also asymptotic
to $\gamma/2$, even with unrestricted queries.
:::

:::{prf:proof}
For each nonzero $z$ the pairs $\{x,x\oplus z\}$ give $N/2$ independent
fair signs in the autocorrelation. By {prf:ref}`thm-hoeffding-inequality`
the probability of any absolute autocorrelation off zero exceeding
$\rho=\sqrt{8\log N/N}$ is at most $2Ne^{-N\rho^2/4}=2/N$.
On the remaining event, splitting $\mathbf{1}_C$ along the constant
direction and its orthogonal complement gives $\tau^2\le\gamma+\rho^2$.
{prf:ref}`lem-query-spectral-condition` applies to every sequence in
these events. Taking maxima and using {prf:ref}`prop-parallel-query-upper`
proves the worst-input assertion.

Given common states $\psi_x$, prepare instead
$N^{-1/2}\sum_{a\in X}e_a\otimes\psi_{x\oplus a}$. Controlled known bit
flips after each query implement the translations. On branch $a$ use the
measurement for $y\mapsto f(y\oplus a)$, preserving the guarantee.
The coefficient of $\chi_S(x)$ now has first factor $\chi_S/\sqrt N$.
Hence the coefficients are orthogonal and {prf:ref}`prop-query-amplitudes`
realises these states in parallel. This gives the lower bound. The common
preparation of {prf:ref}`prop-parallel-query-upper` supplies the upper bound.
:::

:::{prf:corollary} Addressed parities
:label: cor-query-address-parities

Under the same assumptions, put $L=\log(1/\gamma)$. There are functions
with both parallel errors asymptotic to $\gamma/2$ that can be computed
exactly with $O(n(\log L)/L+\log n)=o(n)$ unrestricted queries.
:::

:::{prf:proof}
Take $m=\lceil9\log_2 n\rceil$ address bits and $k=n-m$ data bits.
For each address $a$ choose a random subset $S_a$ of the data positions,
making all inclusion decisions independently with probability $p=100(\log L)/L$.
Return the parity of the selected bits. Eventually $p<1/4$ and $kp\ge20\log n$
since $L\le n\log2$.

Put $M=2^m$. A collision has probability at most $M^2(1-2p(1-p))^k$.
Since $\mathbb E\exp(|S_a|)\le\exp((e-1)kp)$, the chance of any size exceeding
$3kp+20\log n$ is at most $Mn^{-20}$. By {prf:ref}`thm-hoeffding-inequality`
the probability that any empirical character mean on these subsets differs
from its expectation by more than $n^{-3}$ is at most $2^{k+1}\exp(-Mn^{-6}/8)$.
All three bounds tend to zero. Fix a table avoiding these events. Reading
the address and then the selected data gives the asserted query count.

For every address frequency $T$, $\widehat F(T,S_a)=\chi_T(a)/M$ by
orthogonality on the data cube. All other coefficients vanish. Hence $K$
averages address frequencies and convolves data frequencies with the empirical
law. Replacing it by the true law changes the operator norm by at most
$n^{-3}$ since characters diagonalise convolution. The new operator on data
is independent bit noise with correlation $s=1-2p$, with multipliers $s^j$
in degree $j$. Thus $\delta\ge p$ eventually. We use the cube noise inequality
without proof. In uniform probability norms this noise maps $L^{1+s^2}$
to $L^2$ with norm one. Address averaging is contractive, so
$$
 \tau\le\gamma^{1/(1+s^2)-1/2}+n^{-3}
 \le e^{-pL/2}+n^{-3}=o(\sqrt\delta).
$$
Apply {prf:ref}`lem-query-spectral-condition`.
:::

(sec-quantum-last-query)=
## Exact computation and the last query

:::{prf:proposition} One missing character
:label: prop-one-missing-character

For $q=n-1$,
$$
 E(n,q)=E^{\mathrm{SOS}}(n,q)=\frac{1}{1+(N-1)^2}.
$$
If $f$ is bent, meaning that $\widehat F(S)^2=1/N$ for every $S$, then
$e_q^{\mathrm{par}}(f)=1/(2(N+1))$.
:::

:::{prf:proof}
To approximate the indicator of a singleton $\{x_0\}$ by a sum of squares,
collect the functions being squared into a vector $g$. Its full-parity
coefficient vanishes. Isolating $g(x_0)$ gives $\sqrt{1-e}\le(N-1)\sqrt e$
at error $e$. This proves the lower bound even for the relaxation.
We use the exact query classification without proof. Apart from singleton
indicators and their complements every function is computable exactly with
at most $n-1$ queries.

Multiply each state in {prf:ref}`prop-cube-interrogation` by the sign
of the omitted character. The resulting vectors $\phi_x$ sum to zero and
have pairwise inner products $-1/(N-1)$ for distinct inputs. Let $A,D$ be
the two nonempty classes of sizes $a,b$, with $F=1$ on $A$.
The two spaces of differences within classes are orthogonal to one another
and to $s=\sum_A\phi_x=-\sum_D\phi_x$. Subtracting the class means $s/a$
and $-s/b$ leaves vectors in the respective difference spaces.
Since $\|s\|^2=ab/(N-1)$, the squared lengths on the common line are
$c_A=b/(a(N-1))$ and $c_D=a/(b(N-1))$. Output the class on its difference
space and output $A$ with probability $c_A/(c_A+c_D)$ on the line. The error
in either class is $ab/((N-1)(a^2+b^2))$. For $a=1$ or $b=1$ this gives
the required upper bound.

For bent $f$, $|a-b|=\sqrt N$ by the constant coefficient. This measurement
therefore gives error $1/(2(N+1))$. For any parallel states write $\chi$ for
full parity and $w=\sum_A\chi(x)\psi_x=-\sum_D\chi(x)\psi_x$.
The coefficient of each $v_S$ in this sum has modulus $\sqrt N/2$ by
$\mathbf{1}_A=(1+F)/2$ and bentness. Orthogonality gives $\|w\|^2=N/4$.
If $G$ detects $A$ at error $e$, the two expressions give
$\|(I-G)^{1/2}w\|\le a\sqrt e$ and $\|G^{1/2}w\|\le b\sqrt e$.
Thus $N/4\le(a^2+b^2)e$, proving optimality.
:::

:::{prf:example} A symmetric bent function
:label: ex-query-symmetric-bent

For even $n$ put $f(x)=\sum_{i<j}x_ix_j\bmod 2$. At
$q=\lfloor n/2+n^{5/12}\rfloor$ its unrestricted error tends to zero
while the lower limit of its parallel error is at least $(1-1/\sqrt2)/2$.

Indeed, the linear part of the difference $f(x\oplus z)-f(x)$ has vector
$(I+\mathbf{1}\mathbf{1}^T)z$ over the two-element field. The matrix squares
to the identity for even $n$. Thus for $z\ne0$ the difference is balanced,
so all nonconstant eigenvalues of $K$ vanish. Hence $K$ has all entries $1/N$,
giving bentness. In the proof of {prf:ref}`lem-query-spectral-condition`,
$u^TKu=(\sum_S u_S)^2/N\le\alpha$. The parallel error is therefore at least
$(1-\sqrt\alpha)/2$, and $\alpha\to1/2$ by {prf:ref}`cor-de-moivre-laplace`.

For the unrestricted bound we use without proof that the Hamming weight
can be recovered with error at most any fixed $0<\varepsilon<1/2$ using
$n/2+O_\varepsilon(n^{1/3})$ queries. This fits the budget eventually for
each such $\varepsilon$, and $f$ is the parity of the number of pairs of ones.
:::

:::{prf:proposition} Random level sets
:label: prop-random-query-sos

With probability tending to one a uniformly random Boolean function needs
$n$ queries for exact parallel computation, yet both its level indicators
belong to $\mathcal C$ at $q=\lceil n/2+\sqrt{n\log(100n)/2}\rceil$.
:::

:::{prf:proof}
Apply {prf:ref}`thm-parallel-query-limit` at $n-1$ to see that even the
average error is positive with probability tending to one.
At the displayed budget $\gamma\le1/(100n)$ by {prf:ref}`thm-hoeffding-inequality`.
We may assume $\gamma>0$. Put $A_x=Re_xe_x^TR$ and
$H=\sum_x F(x)A_x$, so $\sum_x A_x^2=\gamma R$.

For symmetric matrices $H,J$ and integers $r\ge0$,
$$
 \operatorname{tr}((H-J)(H^{2r+1}-J^{2r+1}))
 \le\frac{2r+1}{2}\operatorname{tr}((H-J)^2(H^{2r}+J^{2r})).
$$
Indeed in separate eigenbases each side is a sum of the corresponding scalar
expressions weighted by squared overlaps. The scalar bound follows by
integrating the convex derivative of $t^{2r+1}$ between the eigenvalues.
Write $H_x$ for $H$ with sign $x$ reversed. By symmetry,
$$
 \mathbb E\operatorname{tr}H^{2r+2}
 =\frac14\sum_x\mathbb E\operatorname{tr}((H-H_x)(H^{2r+1}-H_x^{2r+1}))
 \le(2r+1)\gamma\,\mathbb E\operatorname{tr}H^{2r}.
$$
Iteration and Markov's inequality give
$\Pr\{\|H\|>1/2\}\le N(8n\gamma)^n\le(4/25)^n$.

On the remaining event take either class and form $W$ from the columns
$Re_x$ in that class. On the range of $R$, $WW^*=(I\pm H)/2\ge I/4$.
The projection $T=I-W^*(WW^*)^{-1}W$ onto the kernel of $W$ has diagonal
$t_x\ge1-4\gamma$. Put $J_{xy}=T_{xy}^2$. The absolute row sums of $I-J$
are $(1-t_x)(1+2t_x)\le12\gamma$ since $T^2=T$.
The geometric series gives $\|J^{-1}\mathbf{1}-\mathbf{1}\|_\infty
\le12\gamma/(1-12\gamma)<1$. Thus $T\operatorname{diag}(J^{-1}\mathbf{1})T$
is positive semidefinite with unit diagonal. Extending by zero puts its range
in $V$, so its diagonal is the desired sum of squares.
:::

(sec-quantum-vanishing-error)=
## Thresholds at vanishing error

:::{prf:corollary} Two scales of vanishing error
:label: cor-query-threshold-limits

Let $L=\log(1/\varepsilon_n)\to\infty$ and write $M$ for the least query
budget achieving worst error at most $\varepsilon_n$ in a specified model.
Let $r$ invert $s\mapsto s\log(2s)+(1-s)\log(2(1-s))$ on $[1/2,1]$,
using $0\log0=0$ and setting $r(t)=1$ for $t>\log2$.
The following are limits, with intervals enclosing every subsequential limit.
$$
\begin{array}{lcc}
 & (M-n/2)/\sqrt{nL},\quad L=o(n) & M/n,\quad L/n\to a>0\\
\hline
\text{Parallel} & 1/\sqrt2 & r(a)\\
\text{Unrestricted} & [1/2,1/\sqrt2] & [r(a/2),r(a)]\\
\text{Sums of squares} & 1/2 & r(a/2)
\end{array}
$$
:::

:::{prf:proof}
At $q=n/2+b\sqrt{nL}+O(1)$ for fixed $b>0$ and $L=o(n)$ the tilted
lower bound in {prf:ref}`thm-small-error-query-threshold` gives
$\log\gamma\ge-(2b^2+o(1))L$ by $I''(1/2)=4$. The upper bound matches.
At $q=sn+O(1)$ for $1/2<s<1$ the same tilt works since $p\to s<1$,
giving $\log\gamma\ge-nI(s)+o(n)$. The reverse bound follows by applying
Markov's inequality to $\exp(tZ)$ with $t=\log(s/(1-s))$ and using
$\mathbb E\exp(tZ)=((1+\exp t)/2)^n$.
The parallel and relaxed errors have logarithms $\log\gamma+O(1)$ and
$2\log\gamma+O(1)$ respectively. Comparing each with $-L$ just above and
below the proposed limit proves convergence by monotonicity, using the
exact budget $n$ at saturation. The unrestricted threshold lies between them.
:::

% history
Luca Blanchi gives these results in his preprint dated 14 December 2026
(Sections 1–4 of {cite}`BlanchiQuantum2026`). He reports that AI systems
developed the proofs and wrote and reviewed the paper under his direction,
without human mathematical review. The signing estimate uses the Gram–Schmidt
walk, the noise estimate is the Bonami–Beckner inequality, and Blanchi
attributes the exact query classification to Ambainis, Gruska, and Zheng.
He uses the Hamming weight bound of Deng, Hao, Lin, Liu, Mirrokni, Shao, and Woodruff. The exposition is by LogicArtificialis.

% formalisation-note

Blanchi's [statement inventory](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/STATEMENTS.md) relates the manuscript to Lean.
The main file gives the [uniform threshold](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/Solution.lean#L34-L40),
[parallel upper bound](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/Solution.lean#L43-L45),
[worst](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/Solution.lean#L48-L52) and
[typical parallel limits](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/Solution.lean#L55-L62),
[duality and error bounds](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/Solution.lean#L65-L75),
[exact parallel complexity](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/Solution.lean#L78-L81),
[random sums of squares](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/Solution.lean#L84-L87),
[universal limit](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/Solution.lean#L90-L94), and
[addressed parities](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/Solution.lean#L102-L115).
The formal argument for random sums of squares uses duality in place of
the geometric series.

Further files give the
[restricted projection](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumRestrictedProjection.lean#L79),
[signing](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumGSWProjection.lean#L70),
[frame partition](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumMSSFrame.lean#L12),
[spectral criterion](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumSpectralTail.lean#L198),
[noise inequality](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumAddressedNoiseCube.lean#L45), and
[exact query classification](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumAGZClassification.lean#L27).
For one omitted character see the
[unrestricted maximum](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumQueryOneMissingMaximum.lean#L41),
[relaxed maximum](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumSOSOneMissing.lean#L34), and
[bent case](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumQueryBentParallelExact.lean#L52).
For the symmetric example the formalisation proves the
[parallel lower bound](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumBentBudget.lean#L71) and
[adaptive limit](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumHammingSeparation.lean#L12).
The threshold files include the
[moderate deviation limit](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumTailSOS.lean#L69) and
[linear subsequence bounds](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumTailLinearUnrestricted.lean#L14).

For background see Mathlib's
[binomial law](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Probability/Distributions/Binomial.lean#L54-L56) and
[independent sum bound](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Probability/Moments/SubGaussian.lean#L770-L775),
and Tau Ceti's [positivity of Gram matrices](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/Analysis/CStarAlgebra/Module/Gram.lean#L78-L82), which specialises to complex Hilbert spaces.
