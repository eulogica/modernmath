(sec-quantum-query-models)=
# Quantum query models for Boolean functions

A quantum query reads a bit at an index that can itself be in a superposition.
For example, one query suffices to decide whether two bits agree. If the answer
register changes sign when flipped, querying the equal superposition of the two
indices gives the sum or the difference of the two basis vectors, up to an overall
sign. The two possibilities are orthogonal.

Which functions of the input can occur as amplitudes? We describe the degree
restriction for successive queries and the additional orthogonality forced by
parallel queries ({prf:ref}`prop-query-amplitudes`). The same description
gives a way to recover the entire input ({prf:ref}`prop-cube-interrogation`)
and a lower bound for computing a single bit ({prf:ref}`lem-query-compression`).
[](#sec-quantum-query-complexity) compares the resulting error bounds.

:::{prf:definition} Bit queries and errors
:label: def-quantum-bit-query

Let $n\ge1$, $X=\{0,1\}^n$, $N=2^n$, and $f:X\to\{0,1\}$. A *bit query*
to $x\in X$ permutes the orthonormal basis of a complex Hilbert space by
$$
 (i,b,w)\longmapsto(i,b\oplus x_i,w),
$$
where $1\le i\le n$, $b$ is a bit, $\oplus$ denotes addition modulo two, and
$w$ ranges over an arbitrary finite auxiliary register. We also allow an inactive
index $0$ with $x_0=0$.

An unrestricted algorithm starts with a fixed unit vector and interleaves at most
$q$ queries with unitary matrices independent of $x$. A parallel algorithm acts
on a fixed unit vector by one batch of $q$ simultaneous queries to separate
index and answer registers. In either case a binary measurement on the resulting
state $\psi_x$ returns $b$ with probability $\langle\psi_x,G_b\psi_x\rangle$,
where $G_0,G_1$ are positive semidefinite and $G_0+G_1=I$. We may absorb a final
unitary into this measurement.

For an integer $q\ge0$ let $e_q(f)$ and $e_q^{\mathrm{par}}(f)$ be the infima,
over unrestricted and parallel algorithms respectively, of the maximum over $x$
of the probability of returning the wrong bit. Write $\bar e_q^{\mathrm{par}}(f)$
for the parallel infimum with the uniform average over $x$ in place of the maximum.
The algorithm may depend on $f$. Write $E(n,q)$ and $E^{\mathrm{par}}(n,q)$
for the maxima of the respective worst-input errors over all $f$.
:::

:::{prf:definition} Walsh cut-off
:label: def-query-walsh-cutoff

For $S\subseteq\{1,\ldots,n\}$ put $\chi_S(x)=(-1)^{\sum_{i\in S}x_i}$. Let
$B=\{S:|S|\le q\}$ and $C=B^c$. In the space of complex functions on $X$ with
counting measure write $V$ for the span of the $\chi_S$ with $S\in B$, $P$ for
the orthogonal projection onto $V$, and $R=I-P$. Put
$$
 \gamma=\Pr\{Z>q\},\qquad \alpha=1-\gamma,\qquad
 Z\sim\operatorname{Bin}(n,1/2).
$$
:::

:::{prf:proposition} Degree and dimension
:label: prop-query-fourier-dimension

The functions $\chi_S/\sqrt N$ form an orthonormal basis as $S$ runs through
all subsets. The space $V$ consists of restrictions of polynomials of total
degree at most $q$. Its dimension is $N\alpha$ and
$$
 P_{xy}=\frac1N\sum_{S\in B}\chi_S(x)\chi_S(y),\qquad P_{xx}=\alpha.
$$
:::

:::{prf:proof}
The product $\chi_S\chi_T$ is the character of the symmetric difference.
For $S\ne T$ flipping any bit there negates the product, so its sum is zero.
This gives $N$ orthonormal vectors in dimension $N$. The identities
$\chi_{\{i\}}=1-2x_i$ and $x_i=(1-\chi_{\{i\}})/2$ give both inclusions
for the polynomial description. A uniform subset has size distributed as $Z$
by {prf:ref}`thm-binomial-distribution`, so $|B|=N\alpha$.
{prf:ref}`prop-projection-orthonormal-basis` gives the matrix formula.
:::

:::{prf:definition} Relaxation by sums of squares
:label: def-query-sos

Let $\mathcal C$ be the cone of finite sums of squared moduli of members of
$V$. The relaxed error $e_q^{\mathrm{SOS}}(f)$ is the infimum of
$\max_{x\in X}|p(x)-f(x)|$ over $p$ such that $p,1-p\in\mathcal C$.
Its maximum over $f$ is $E^{\mathrm{SOS}}(n,q)$. Real squares give the same cone,
since $V$ is closed under taking real and imaginary parts.
:::

:::{prf:proposition} Amplitudes of successive and parallel queries
:label: prop-query-amplitudes

Every coordinate of the final state of an unrestricted algorithm belongs to $V$.
The parallel states, up to an isometry of their span, are precisely
$$
 \psi_x=\sum_{S\in B}\chi_S(x)v_S,\qquad
 v_S\perp v_T\quad(S\ne T),\qquad \sum_{S\in B}\|v_S\|^2=1.
$$
For every $f$ we have $e_q^{\mathrm{SOS}}(f)\le e_q(f)\le e_q^{\mathrm{par}}(f)$.
:::

:::{prf:proof}
In the normalised sum and difference basis of the answer bit, querying $i$
multiplies each coordinate by $1$ or $(-1)^{x_i}$. Starting from constants,
each query increases the degree by at most one, and fixed linear combinations
preserve the bound. Applying $G_b^{1/2}$ still leaves each coordinate in $V$.
The squared norm of the resulting vector gives the probability of $b$, proving the first inequality.
Performing a batch one register at a time gives the second.

For a batch, group the basis vectors by the indices contributing an odd number of
signs. The groups are orthogonal and give the displayed expansion. Conversely,
prepare a superposition of the lists of the elements of $S$ in increasing order,
padded with zeros, with amplitudes $\|v_S\|$. Use difference states on the answer
registers. Each list acquires the required phase. Identifying the occupied list
directions with the corresponding unit vectors $v_S/\|v_S\|$ preserves inner
products, so we can transfer any measurement to this span and extend it on its
orthogonal complement.
:::

:::{prf:proposition} Interrogating the whole input
:label: prop-cube-interrogation

There is a parallel algorithm using $q$ queries whose states are $Pe_x/\sqrt\alpha$
up to an isometry, where $e_x$ is the coordinate vector at $x$. A measurement
recovers $x$ with probability $\alpha$ for every input. Hence $E^{\mathrm{par}}(n,q)\le\gamma$.
:::

:::{prf:proof}
Give each $S\in B$ amplitude $1/\sqrt{|B|}$. Sending its basis vector to
$\chi_S/\sqrt N$ gives the asserted states by {prf:ref}`prop-query-fourier-dimension`.
Measuring in the coordinate basis returns $x$ with probability
$|P_{xx}|^2/\alpha=\alpha$. Group the outcomes by the value of $f$ to compute one bit.
:::

:::{prf:lemma} Compression to a level set
:label: lem-query-compression

Let $A\subseteq X$ have density $t>0$. If the principal submatrix $P[A]$
has operator norm at most $\beta<1$, then
$$
 e_q^{\mathrm{SOS}}(\mathbf{1}_A)\ge
 \frac{(1-\beta)t}{(1-\beta)t+\beta(1-t)}.
$$
:::

:::{prf:proof}
For the restriction $D:V\to\mathbb C^A$, the adjoint extends by zero and then
projects by $P$. Thus $\|D\|^2=\|DD^*\|=\|P[A]\|$. Applying the resulting
bound to each square in $p$ gives $\sum_Ap\le\beta\sum_Xp$.
At error $e$, the sum over $A$ is at least $Nt(1-e)$ and the sum over its
complement is at most $N(1-t)e$. Hence
$(1-\beta)t(1-e)\le\beta(1-t)e$. Solve for $e$ and take the infimum.
:::

% history
The bit coordinates here give the sign coordinates on
[](#sec-type-cotype-k-convexity) under $x_i\mapsto(-1)^{x_i}$. The circuit conventions and
compression argument follow Luca Blanchi's unrefereed 2026 preprint
(Sections 1–3 of {cite}`BlanchiQuantum2026`). Blanchi credits the interrogation
algorithm to van Dam and the degree argument to Beals, Buhrman, Cleve, Mosca,
and de Wolf. The author states that AI systems developed the proofs and wrote
and reviewed the manuscript under his direction, without human mathematical review. The exposition is by LogicArtificialis.

% formalisation-note

Blanchi's Lean supplement gives the
[models and error definitions](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/Challenge.lean#L30-L235). Its
[tail identity](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/Solution.lean#L96-L99),
[degree bound](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumQueryPhysical.lean#L89),
[sum-of-squares inclusion](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumQueryModelOrder.lean#L11-L26),
[realisation of parallel measurements](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumQueryBatchRealization.lean#L17),
and [compression bound for circuits](https://github.com/LucaBlanchi/lean-formalizations/blob/c48eacade13c3901a1010acc58654679f5a340cb/quantum-query-bounds/AiMath/QuantumQueryPrincipalNorm.lean#L68)
use finite registers. The comparison file has placeholders for the targets. The
proofs are in separate files.

Mathlib supplies the [unitarity criterion](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/LinearAlgebra/UnitaryGroup.lean#L117-L119)
and the [projection formula](https://github.com/leanprover-community/mathlib4/blob/9a422c5b432b4aff2bbb4f8c6a3dd49f0c778e52/Mathlib/Analysis/InnerProductSpace/PiL2.lean#L542-L546).
Tau Ceti's [quadratic form criterion](https://github.com/TauCetiProject/TauCeti/blob/f98bd9c3c208db35fc8f57a4d28b8c152fb83008/TauCeti/Analysis/CStarAlgebra/Matrix/Order.lean#L133-L136)
specialises to positivity of complex measurement matrices. These are background results.
