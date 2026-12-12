(sec-ea-catalogue)=
# A catalogue of extremely amenable groups

Extremely amenable groups arise from concentration of measure, from structural
Ramsey theory, and as stabilisers inside groups whose universal minimal flow
is metrizable. This section collects the main examples; groups and
topologies are as in the cited sources.

:::{prf:theorem} {cite:t}`Pestov2002`
:label: thm-pestov-urysohn

The isometry group $\mathrm{Iso}(\mathbb{U})$ of the Urysohn universal
complete separable metric space $\mathbb{U}$, with the compact-open topology, is
extremely amenable. The same holds for sufficiently homogeneous generalised
Urysohn metric spaces, and together with a theorem of Uspenskij this shows that
every topological group embeds into an extremely amenable group.
:::

:::{prf:theorem} {cite:t}`GiordanoPestov2007`
:label: thm-giordano-pestov

1. The group of measure-preserving automorphisms of a standard Lebesgue
   space with a non-atomic measure, with the weak topology, is extremely
   amenable.
2. The isometry groups of the spaces $L^p(0,1)$, $1\leq p<\infty$, are
   extremely amenable. For $p=2$, compare
   {prf:ref}`thm-gromov-milman`, which this extends.
3. A measure class preserving equivalence relation $R$ on a standard Borel
   space is amenable if and only if its full group $[R]$, with the uniform
   topology, is extremely amenable.
4. A von Neumann algebra is approximately finite-dimensional if and only if
   its unitary group, with the strong topology, is the product of an extremely
   amenable group and a compact group.

:::

:::{prf:remark} Groups of measurable maps
:label: rem-l0

The group $L^0(I,U(1))$ of measurable maps from the unit interval to the circle
group, with the topology of convergence in measure, is extremely amenable. This
was proved by Glasner and, independently and unpublished, by Furstenberg and
Weiss; see {cite}`GiordanoPestov2007`. Glasner also constructed an
infinite monothetic extremely amenable Polish group
({prf:ref}`thm-glasner-monothetic`).
:::

(sec-ind-trace-ea)=
## Unitary groups in the trace norm

The unitary groups of trace-class perturbations of the identity are extremely
amenable in the trace norm, by a variance estimate for Lipschitz functions along
the subgroups $\operatorname{SU}(m)$ of $\operatorname{SU}(N)$. The results of this
subsection are due to Codenotti, Geiß and Lupini, from a preprint posted on
Zenodo {cite}`LupiniInductive2026`, which has not been refereed; its posted version,
of 13 September 2026, lists Codenotti and Lupini as its authors. The same union of the
groups $\operatorname{SU}(n)$ with its finest group topology, the final topology,
is not extremely amenable ([](#sec-inductive-limits)).

Let $G_{\mathrm{alg}}=\bigcup_n\operatorname{SU}(n)$, for the standard block embeddings,
and write $G_{\mathrm{tr}}$ for $G_{\mathrm{alg}}$ with the topology of the unnormalised
trace-norm metric $d_1(g,h)=\operatorname{Tr}\lvert g-h\rvert$. The completion of
$G_{\mathrm{tr}}$ is

$$
\operatorname{SU}_1=\{u\in\operatorname{U}(\ell^2):u-I\in\mathcal S_1,\ \det_F(u)=1\},
$$ (eq-ind-suone)

where $\mathcal S_1$ is the ideal of trace-class operators and $\det_F$ is the
Fredholm determinant. Averaging over a compact subgroup $K$ is written
$\operatorname{Avg}_K$; the orthogonal projection onto the $K$-fixed vectors in a
unitary representation is written $\operatorname{P}^{\mathrm{fix}}_K$. For a compact
group $K$ with normalised Haar measure,

$$
\operatorname{Var}_{k\in K}\phi(k)
:=\int_K\lvert\phi(k)-\int_K\phi(k')\,\mathrm d k'\rvert^2\,\mathrm d k.
$$ (eq-ind-variance-convention)

(sec-ind-relative)=
### A relative variance estimate

Work in the compact group $\operatorname{SU}(N)$ with
$d_1(g,h)=\operatorname{Tr}\lvert g-h\rvert$, without normalising by $N$. Fix $N>m\ge2$
and write $K=\operatorname{SU}(m)$ for the upper-left block subgroup.

#### A representation inequality.

Let $e_{ij}$ be matrix units. In a finite-dimensional unitary
representation $\pi$ of $\operatorname{SU}(N)$, extend the differential complex
linearly to $\mathfrak{sl}_N(\mathbb C)$ and write
$E_{ij}=d\pi(e_{ij})$ for $i\ne j$. Then
$E_{ij}^*=E_{ji}$. Define

$$
Q=\sum_{i=1}^m\sum_{a=m+1}^N
\bigl(E_{ia}E_{ai}+E_{ai}E_{ia}\bigr).
$$ (eq-ind-cross-casimir)

The operator is positive and commutes with $K$: its summands form the
sum of squares over an orthonormal basis of the cross-block subspace,
which is invariant under conjugation by $K$.

:::{prf:lemma} Lemma 9.1 of {cite}`LupiniInductive2026`
:label: lem-ind-relative-gap

Let $\operatorname{P}^{\mathrm{fix}}_K$ be the orthogonal projection onto the $K$-fixed vectors.
Then

$$
Q\ge(N-m)(I-\operatorname{P}^{\mathrm{fix}}_K).
$$ (eq-ind-relative-gap)

More precisely, on a $K$-isotypic component of highest weight
$\lambda$, $Q\ge(N-m)R$, where
$R=\lambda_1-\lambda_m$ is the highest-weight spread.
:::

:::{prf:proof}
Set $Z=d\pi(e_{11}-e_{mm})$. Matrix-unit commutators give the
following identity of self-adjoint operators:

$$
\begin{aligned}
Q-(N-m)Z
={}&2\sum_{a>m}\bigl(E_{a1}E_{1a}+E_{ma}E_{am}\bigr)\\
&+\sum_{i=2}^{m-1}\sum_{a>m}
\bigl(E_{ia}E_{ai}+E_{ai}E_{ia}\bigr)\ge0.
\end{aligned}
$$ (eq-ind-positive-identity)

The second sum is empty if $m=2$. Each term on the right is of the
form $T^*T$ or $TT^*$. For example, the identity follows by subtracting

$$
\sum_{a>m}\bigl([E_{1a},E_{a1}]-[E_{ma},E_{am}]\bigr)=(N-m)Z
$$

from {eq}`eq-ind-cross-casimir`.

On a highest-weight vector of an irreducible $K$-type, $Z$ acts by
$R=\lambda_1-\lambda_m$. For a nontrivial type, $R$ is a positive
integer. Since $Q$ is self-adjoint and commutes with $K$, each
eigenspace of $Q$ is $K$-invariant. Apply
{eq}`eq-ind-positive-identity` to a highest-weight vector in each
irreducible summand of each eigenspace. It follows that the
corresponding eigenvalue of $Q$ is at least $(N-m)R$. This also
handles multiplicities. Positivity on the trivial type completes
{eq}`eq-ind-relative-gap`.
:::

#### Cross-block energy.

For $i\le m<a$, put

$$
X_{ia}=\frac{e_{ia}-e_{ai}}{\sqrt2},\qquad
Y_{ia}=\frac{\mathrm i(e_{ia}+e_{ai})}{\sqrt2}.
$$

These are Hilbert–Schmidt orthonormal in $\mathfrak{su}(N)$ for
$\langle X,Y\rangle=-\operatorname{Tr}(XY)$. Write
$D_Xf(g)=\left.\frac{\mathrm d}{\mathrm dt}\right|_{t=0}f(e^{tX}g)$.

:::{prf:lemma} Lemma 9.2 of {cite}`LupiniInductive2026`
:label: lem-ind-energy

If $f$ is smooth, real, and $L$-Lipschitz for $d_1$, then at every
$g\in\operatorname{SU}(N)$,

$$
\sum_{i\le m<a}\bigl(\lvert D_{X_{ia}}f(g)\rvert^2+
\lvert D_{Y_{ia}}f(g)\rvert^2\bigr)\le2mL^2.
$$ (eq-ind-energy-bound)
:::

:::{prf:proof}
For traceless Hermitian $A$,
$\lvert df_g(\mathrm iAg)\rvert\le L\lVert A\rVert_1$.
Extend this real linear functional from the traceless Hermitian
subspace by Hahn–Banach. Trace-norm duality gives a Hermitian
matrix $B$ with

$$
df_g(\mathrm iAg)=\operatorname{Tr}(BA),\qquad \lVert B\rVert_{\mathrm{op}}\le L.
$$

The extension is determined only up to adding a real multiple of the
identity, since the trace annihilates the traceless Hermitian subspace;
the entries $B_{ia}$ with $i\le m<a$, which are the only ones used
below, are the same for every admissible extension. The choice of $B$ is
pointwise; no measurable choice is required.
Let $P_m$ be projection onto the first $m$ coordinates. Direct
calculation gives

$$
\begin{aligned}
\sum_{i\le m<a}\bigl(\lvert D_{X_{ia}}f(g)\rvert^2+
\lvert D_{Y_{ia}}f(g)\rvert^2\bigr)
&=2\sum_{i\le m<a}\lvert B_{ia}\rvert^2\\
&=2\lVert P_mB(I-P_m)\rVert_{\mathrm{HS}}^2\le2mL^2.
\end{aligned}
$$
:::

:::{prf:theorem} Theorem 9.3 of {cite}`LupiniInductive2026`
:label: thm-ind-variance

Every real $L$-Lipschitz $f$ on $(\operatorname{SU}(N),d_1)$ satisfies

$$
\int_{\operatorname{SU}(N)}\operatorname{Var}_{k\in K}f(kh)\,\mathrm d h\le\frac{2mL^2}{N-m}.
$$ (eq-ind-variance)

For a finite collection $f_1,\ldots,f_r$ with respective Lipschitz
constants $L_1,\ldots,L_r$, some $h\in\operatorname{SU}(N)$ satisfies

$$
\sum_{i=1}^r\operatorname{Var}_{k\in K}f_i(kh)
\le\frac{2m}{N-m}\sum_{i=1}^rL_i^2.
$$ (eq-ind-finite-variance)
:::

:::{prf:proof}
Use the left regular representation $U(k)f(g)=f(k^{-1}g)$.
Its differential is $-D_X$, so the operator in
{eq}`eq-ind-cross-casimir` is

$$
Q=-\sum_{i\le m<a}(D_{X_{ia}}^2+D_{Y_{ia}}^2).
$$

Peter–Weyl decomposition applies {prf:ref}`lem-ind-relative-gap` to
each finite-dimensional summand. Summing the resulting quadratic-form
inequality and integrating by parts gives, for smooth $f$,

$$
\lVert f-\operatorname{Avg}_Kf\rVert_2^2\le\frac{1}{N-m}
\int_{\operatorname{SU}(N)}\sum_{i\le m<a}
\bigl(\lvert D_{X_{ia}}f\rvert^2+\lvert D_{Y_{ia}}f\rvert^2\bigr)\,\mathrm d g.
$$ (eq-ind-form-bound)

Here $(\operatorname{Avg}_Kf)(g)=\int_Kf(kg)\,\mathrm d k$, which is the projection
$\operatorname{P}^{\mathrm{fix}}_K$ of {prf:ref}`lem-ind-relative-gap` for the left regular
representation. Haar invariance shows that

$$
\lVert f-\operatorname{Avg}_Kf\rVert_2^2=\int_{\operatorname{SU}(N)}\operatorname{Var}_{k\in K}f(kg)\,\mathrm d g.
$$

{prf:ref}`lem-ind-energy` proves {eq}`eq-ind-variance` for smooth functions.
The quadratic-form passage can equivalently be obtained first for
finite Peter–Weyl sums and then by their convergence in the relevant
first-order Sobolev norm.

For general Lipschitz $f$, pass to the right convolutions
$f_\varepsilon(g)=\int_{\operatorname{SU}(N)}f(gu)\varphi_\varepsilon(u)\,\mathrm d u$ with a
smooth nonnegative Haar approximate identity $\varphi_\varepsilon$.
Right convolution is smooth in the left translation directions
differentiated above. Right invariance of $d_1$ preserves the Lipschitz
constant, and the convolutions converge uniformly. Their variances
therefore converge uniformly, proving {eq}`eq-ind-variance`. Sum the
inequality over $i$ and choose a point where the sum is no greater
than its average to obtain {eq}`eq-ind-finite-variance`.
:::

In particular, if

$$
\Delta_{m,r}(N)=
\sup_{\substack{f_i:\operatorname{SU}(N)\to[0,1]\\\operatorname{Lip}_{d_1}(f_i)\le1}}
\min_{h\in\operatorname{SU}(N)}\sum_{i=1}^r\operatorname{Var}_{k\in\operatorname{SU}(m)}f_i(kh),
$$

then $\Delta_{m,r}(N)\le2mr/(N-m)$. The functions in the supremum
may depend on $N$.

### Extreme amenability

The following elementary dynamical lemma makes the passage from finite
observables to fixed points explicit.

:::{prf:lemma} Lemma 10.1 of {cite}`LupiniInductive2026`
:label: lem-ind-variance-to-fixed

Let a metrizable topological group $\Gamma$ have a compatible right-invariant
metric and contain an increasing sequence of compact subgroups $K_m$
with dense union. Suppose that for each $m$ and every finite family
of bounded real Lipschitz functions $b_1,\ldots,b_r$ on $\Gamma$,

$$
\inf_{h\in\Gamma}\sum_i\operatorname{Var}_{k\in K_m}b_i(kh)=0.
$$ (eq-ind-flatness-hyp)

Then $\Gamma$ is extremely amenable.
:::

:::{prf:proof}
Consider a continuous action of $\Gamma$ on a nonempty compact Hausdorff
space $Z$, and fix $z_*\in Z$. If $A\in C(Z,\mathbb R)$, the orbit
function $a(g)=A(gz_*)$ is bounded and right-uniformly continuous,
since

$$
\sup_g\lvert a(ug)-a(g)\rvert\le
\sup_{z\in Z}\lvert A(uz)-A(z)\rvert\longrightarrow0.
$$

For a compatible right-invariant metric this is ordinary uniform
continuity, since $d(ug,g)=d(u,e)$ for all $g$. Every bounded uniformly continuous real function on a
metric space is uniformly approximable by bounded Lipschitz
functions. For example, the functions
$a_L(x)=\inf_y\{a(y)+L d(x,y)\}$ are bounded and $L$-Lipschitz
and converge uniformly to $a$ as $L\to\infty$. Uniform continuity
controls points with $d(x,y)$ small, and boundedness excludes all
other points once $L$ is large.

Fix a finite subset $S\subseteq K_m$, finitely many
$A_1,\ldots,A_r\in C(Z,\mathbb R)$, and $\varepsilon>0$. Approximate the
associated orbit functions $a_i$ uniformly by bounded Lipschitz
functions $b_i$. Given $h$, let $c_i=\int_{K_m}b_i(kh)\,\mathrm d k$.
For $s\in S$, Haar invariance and $\lvert v-w\rvert^2\le
2\lvert v-c_i\rvert^2+2\lvert w-c_i\rvert^2$ give

$$
\int_{K_m}\sum_{s\in S}\sum_i
\lvert b_i(skh)-b_i(kh)\rvert^2\,\mathrm d k
\le4\lvert S\rvert\sum_i\operatorname{Var}_{k\in K_m}b_i(kh).
$$

By {eq}`eq-ind-flatness-hyp`, choose $h$ making the right side
arbitrarily small and then a $k$ where the integrand is small.
Choosing the uniform approximations sufficiently accurate produces
$z=khz_*$ such that

$$
\lvert A_i(sz)-A_i(z)\rvert<\varepsilon\qquad(s\in S,\ 1\le i\le r).
$$

Every finite subset of $\bigcup_mK_m$ lies in a common stage.
Compactness of $Z$, applied to the closed finite sets of approximate
fixed-point conditions, now gives a point at which
$A(sz)=A(z)$ for every $A\in C(Z,\mathbb R)$ and every
$s\in\bigcup_mK_m$. Continuous real functions separate points of
$Z$, so this point is fixed by the dense union. Continuity makes it
fixed by all of $\Gamma$.
:::

:::{prf:lemma} Lemma 10.2 of {cite}`LupiniInductive2026`
:label: lem-ind-density

The trace-norm completion of $G_{\mathrm{tr}}$ is $\operatorname{SU}_1$.
:::

:::{prf:proof}
The set $\operatorname{SU}_1$ is closed in $I+\mathcal S_1$ for the trace norm:
unitarity is closed under operator-norm convergence, and the
Fredholm determinant is trace-norm continuous. Thus it is complete.

Let $u\in\operatorname{SU}_1$. Functional calculus gives $u=e^{\mathrm iA}$
with $A=A^*\in\mathcal S_1$: choose principal arguments for the eigenvalues
of $u$, which accumulate only at $1$ because $u-I$ is compact
(so only finitely many eigenvalues can lie near $-1$), using
$\lvert t\rvert\le(\pi/2)\lvert e^{\mathrm it}-1\rvert$ for $\lvert t\rvert\le\pi$.
The identity $\det_F(e^{\mathrm iA})=e^{\mathrm i\operatorname{Tr} A}$ gives
$\operatorname{Tr} A\in2\pi\mathbb Z$.

Let $P_n$ be the standard coordinate projection and put
$A_n=P_nAP_n$. Define $h_n$ on the first $n+1$ coordinates by

$$
h_n=e^{\mathrm iA_n|_{P_n\ell^2}}
\oplus e^{-\mathrm i\operatorname{Tr} A_n},
$$

and extend it by the identity. Then $h_n\in\operatorname{SU}(n+1)$.
Since $A_n\to A$ in trace norm, the integral formula for the
difference of two exponentials gives
$\lVert e^{\mathrm iA_n}-e^{\mathrm iA}\rVert_1\le\lVert A_n-A\rVert_1$.
Also $e^{-\mathrm i\operatorname{Tr} A_n}\to1$. The triangle inequality therefore
gives $h_n\to u$ in trace norm.
:::

:::{prf:theorem} Codenotti–Geiß–Lupini, Theorem 1.5 of {cite}`LupiniInductive2026`
:label: thm-lupini-trace-class

The group

$$
SU_1=\{u\in U(\ell^2) : u-I \text{ is trace class and } \det(u)=1\},
$$

where $\det$ is the Fredholm determinant, is extremely amenable in the
topology of the trace norm $\|u-v\|_1=\mathrm{Tr}|u-v|$, and so is its dense
subgroup $\bigcup_nSU(n)$ with the same topology.
:::

:::{prf:proof}
Here $G_{\mathrm{tr}}$ is $\bigcup_n\operatorname{SU}(n)$ with the trace-norm metric,
and $\operatorname{SU}_1$ is its completion {eq}`eq-ind-suone`. For either
$\Gamma=G_{\mathrm{tr}}$ or $\Gamma=\operatorname{SU}_1$, restrict any finite
family of bounded Lipschitz functions on $\Gamma$ to $\operatorname{SU}(N)$.
For each fixed $m$, inequality {eq}`eq-ind-finite-variance` tends to
zero as $N\to\infty$. Thus {eq}`eq-ind-flatness-hyp` holds.
The trace-norm metric is bi-invariant, in particular right-invariant,
and the compact subgroups
$\operatorname{SU}(m)$ have dense union in $\Gamma$, by {prf:ref}`lem-ind-density` in
the second case. {prf:ref}`lem-ind-variance-to-fixed` proves extreme
amenability.
:::

The variance estimate of {prf:ref}`thm-ind-variance` concerns variance along a
fixed subgroup; it does not assert concentration of a function around its mean over
the entire large group. The final topology on $G_{\mathrm{alg}}$ is strictly finer
than the trace-norm topology; [](#sec-ind-separation) gives an explicit
function separating the two right uniformities.

:::{prf:remark} Summary of the examples in this encyclopaedia
:label: rem-ea-summary

1. The groups of Herer and Christensen ({prf:ref}`rem-herer-christensen`),
   historically the first examples.
2. The unitary group of $\ell^2$ with the strong operator topology
   ({prf:ref}`thm-gromov-milman`), and more generally Lévy groups
   ({prf:ref}`rem-levy`).
3. $\mathrm{Aut}(\mathbb{Q},<)$ and $\mathrm{Homeo}_+[0,1]$
   ({prf:ref}`thm-pestov-ea`).
4. Automorphism groups of Fraïssé limits of Fraïssé order classes with the
   Ramsey property ({prf:ref}`thm-kpt`), such as the order expansions in
   {prf:ref}`ex-kpt-computations`.
5. The stabiliser of the standard chain in $\mathrm{Homeo}(E)$, for $E$ the
   Cantor set ({prf:ref}`ex-standard-chain`), and the stabiliser of a
   generic connected chain in the homeomorphism group of the Lelek fan
   ({prf:ref}`rem-lelek-method`).
6. The group $\operatorname{SU}_1$ of unitary trace-class perturbations of the
   identity with determinant one, and its dense subgroup
   $\bigcup_n\operatorname{SU}(n)$, with the trace norm
   ({prf:ref}`thm-lupini-trace-class`).

By {prf:ref}`cor-lc-not-ea`, none of these groups is locally compact;
according to {cite}`GiordanoPestov2007`, this was first shown by Granirer and
Lau.
:::
