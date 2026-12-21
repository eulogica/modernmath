(sec-simplicial-function-spaces)=
# Simplicial function spaces

Let $H$ be a space of continuous scalar functions on a compact space $K$ that separates the
points of $K$. By {prf:ref}`thm-boundary-representation`, evaluation of the functions in $H$
at a point $t$ is the integral against an $H$-boundary measure on $K$, a measure that comes from
a maximal measure on the dual ball of $H$. The space $H$ is called simplicial if this measure is
unique for every $t$. If $\omega_t$ denotes it, every bounded measurable function $f$ on $K$ has
two dilations, the function $Df$ that takes the value $\int f\,d\omega_t$ at $t$, and the
function $\tilde Df$ that takes the value $\int f\,d|\omega_t|$. If $H$ contains the constants,
then the two functions are equal, and they are Borel functions if $f$ is continuous. Kalenda and
Spurný studied the dilations for spaces without constants, proved that they are Borel
functions in two important cases, and asked whether $\tilde Df$ is always a Borel function and
whether $Df$ is one for real scalars (Section 7 of {cite}`KalendaSpurny2025`).

In this section we show that the two dilations have the same behaviour with respect to universal
measurability, that they are Borel functions for continuous $f$ under a condition that covers
the two cases, and that in general they need not even be universally measurable. If $Df$ is a
Borel function for every continuous $f$, then so is $\tilde Df$, but the converse is false. The
counterexamples are function spaces on the porcupines of [](#sec-graph-porcupines). The
results that are not attributed to other authors are from a preprint of Lupini posted on Zenodo
{cite}`LupiniBoundaryMeasures2026`, some of them in a more general form. The preprint has not
been refereed.

Throughout the section $K$ is a nonempty compact Hausdorff space and $\mathbb{F}$ is
$\mathbb{R}$ or $\mathbb{C}$. For a separating subspace $H$ of $C(K,\mathbb{F})$ we use the
notation $X$, $\varphi$, $\theta$, $M_\psi(H)$ and $\operatorname{Ch}_H(K)$ of
{prf:ref}`def-separating-subspace`.

(sec-dilations)=
## Dilations

:::{prf:definition} Simplicial function spaces
:label: def-simplicial-function-space

Let $H$ be a separating subspace of $C(K,\mathbb{F})$, and put $r(t)=\|\varphi(t)\|$ for
$t\in K$. The space $H$ is *simplicial* if for every $t\in K$ the set $M_{\varphi(t)}(H)$
contains exactly one $H$-boundary measure. This measure is denoted by $\omega_t$. Let

$$
A_c(H)=\{f\in C(K,\mathbb{F}):\mu(f)=f(t)\text{ for all }t\in K\text{ and }\mu\in M_{\varphi(t)}(H)\},
$$

a closed subspace of $C(K,\mathbb{F})$ that contains $H$ (Section 4 of {cite}`KalendaSpurny2025`).
:::

:::{prf:definition} Baire functions and universally measurable functions
:label: def-baire-functions

Let $T$ be a compact Hausdorff space. A function $f\colon T\to\mathbb{F}$ is a *Baire
function* if it is measurable for the $\sigma$-algebra of the Baire sets of $T$, and it is
*universally measurable* if it is measurable for the completion of every $\mu\in P(T)$. If
$T$ is metrizable, this agrees with {prf:ref}`def-universally-measurable`.
:::

:::{prf:definition} Dilations
:label: def-dilation-maps

Let $H$ be a simplicial subspace of $C(K,\mathbb{F})$. For a bounded universally measurable
function $f$ the *signed dilation* $Df$ and the *total dilation* $\tilde Df$ are the
functions on $K$ with

$$
Df(t)=\int_Kf\,d\omega_t,\qquad\tilde Df(t)=\int_Kf\,d|\omega_t|.
$$

A bounded function $f\colon K\to\mathbb{F}$ is *$H$-affine* if it is universally measurable
and $\mu(f)=f(t)$ for all $t\in K$ and $\mu\in M_{\varphi(t)}(H)$
(Section 7 of {cite}`KalendaSpurny2025`).
:::

Since $\|\omega_t\|=r(t)\leq1$, the maps $f\mapsto Df$ and $f\mapsto\tilde Df$ are linear,
$|Df|\leq\tilde D|f|\leq r\sup|f|$, and $Df_n\to Df$ and $\tilde Df_n\to\tilde Df$ pointwise if
$(f_n)$ is a uniformly bounded sequence with $f_n\to f$ pointwise. If $f\in A_c(H)$, then
$Df=f$.

If $H$ contains the constants, then every $M_{\varphi(t)}(H)$ consists of probability measures,
so $Df=\tilde Df$. In this case $Df$ is a Borel function and $H$-affine for every bounded Baire
function $f$ (Fact 7.3(a) and (d) of {cite}`KalendaSpurny2025`); for real scalars see also
Theorem 6.8 of {cite}`LukesMalyNetukaSpurny2010`. This is a special case of
{prf:ref}`cor-collision-points`. For a bounded Borel function $f$ the function $Df$ need
not be universally measurable (Fact 7.3(b) of {cite}`KalendaSpurny2025`).

:::{prf:lemma}
:label: lem-simplicial-choquet-boundary

Let $H\neq0$ be a simplicial subspace of $C(K,\mathbb{F})$.

1. If $t\in\operatorname{Ch}_H(K)$, then $\omega_t$ is the point mass at $t$.
2. For every $y\in\operatorname{ext}X$ the set $\theta^{-1}(y)$ has exactly one element.

See Observation 4.1 and Theorem 6.1 of {cite}`KalendaSpurny2025`.
:::

:::{prf:proof}
Since $X\neq\{0\}$, the extreme points of $X$ have norm one. If $s,t\in\operatorname{Ch}_H(K)$,
$\gamma\in S_{\mathbb{F}}$ and $\gamma\varphi(t)=\varphi(s)$, then
$\gamma\delta_t\in M_{\varphi(s)}(H)$, and $\gamma\delta_t$ is an $H$-boundary measure, since
the point mass at an extreme point is maximal by {prf:ref}`prop-maximal-measures`(3). So
$\gamma\delta_t=\omega_s$. With $t=s$ and $\gamma=1$ this is (1), and in general
$\gamma\delta_t=\delta_s$, so that $\gamma=1$ and $t=s$. If $\alpha\varphi(s)=\beta\varphi(t)$
is an extreme point, then $s,t\in\operatorname{Ch}_H(K)$ by {prf:ref}`lem-phase-map`(2), and
the previous statement for $\gamma=\bar\alpha\beta$ gives (2).
:::

:::{prf:lemma}
:label: lem-bounded-baire

Let $\mathcal{F}$ be a vector space of bounded functions $K\to\mathbb{F}$ that contains
$C(K,\mathbb{F})$ and the pointwise limits of its uniformly bounded sequences. Then
$\mathcal{F}$ contains every bounded Baire function
(Proposition A.47 of {cite}`LukesMalyNetukaSpurny2010`).
:::

:::{prf:proof}
Let $\mathcal{D}$ be the set of the Baire sets whose indicator function is in $\mathcal{F}$. It
contains $K$, the complements of its elements and the countable unions of its disjoint elements.
For $f\in C(K,\mathbb{F})$ the indicator function of $\{f\neq0\}$ is the limit of the functions
$\min(1,n|f|)$, so $\{f\neq0\}\in\mathcal{D}$. These sets are closed under finite intersections
and generate the $\sigma$-algebra of the Baire sets. So $\mathcal{D}$ contains all Baire sets,
and $\mathcal{F}$ contains the uniform limits of the linear combinations of their indicator
functions.
:::

The next two lemmas describe the measures $\omega_t$ by means of maximal measures on $X$.

:::{prf:lemma}
:label: lem-unique-maximal

Let $X$ be a compact convex set, and let $W$ be the set of the points $p\in X$ that are the
barycentre of exactly one maximal probability measure $\nu_p$ on $X$.

1. If $p\in W$ and $\rho\in P(X)$ has barycentre $p$, then $\rho\prec\nu_p$. If $c$ is a
   continuous convex function on $X$, then $\nu_p(c)=\hat c(p)$ for $p\in W$.
2. For every bounded Baire function $f$ on $X$ the map $p\mapsto\nu_p(f)$ is a Borel function
   on $W$.
3. Let $\mu\in M^+(K)$, and let $p\colon K\to W$ be a map such that for every $\varepsilon>0$
   there is a compact set $C\subseteq K$ with $\mu(K\setminus C)\leq\varepsilon$ on which $p$ is
   continuous. Then the formula

   $$
   \nu(f)=\int_K\nu_{p(t)}(f)\,d\mu(t)\qquad(f\in C(X))
   $$

   defines a maximal measure $\nu$ on $X$.

The formula in (1) is in Theorem 1.1 of {cite}`Kraus2011`, where it is attributed to Köhn and
Bačák. For (2) see Lemma 6.3 of {cite}`LupiniBoundaryMeasures2026`. For (3) compare
Theorem 6.11 of {cite}`LukesMalyNetukaSpurny2010` and the proof of
Proposition 6.4 of {cite}`LupiniBoundaryMeasures2026`.
:::

:::{prf:proof}
(1) By {prf:ref}`thm-maximal-existence` there is a maximal measure $\nu$ with $\rho\prec\nu$.
It has the same barycentre as $\rho$, so $\nu=\nu_p$. By {prf:ref}`lem-envelopes`(3) we can
choose $\rho$ with $\rho(c)=\hat c(p)$. Then $\hat c(p)=\rho(c)\leq\nu_p(c)\leq\hat c(p)$.

(2) By (1) and {prf:ref}`lem-envelopes`(1) the statement holds if $f$ is continuous and convex.
The differences of two such functions are uniformly dense in $C(X)$ by
{prf:ref}`lem-affine-separation`(1), and $|\nu_p(f)|\leq\sup|f|$, so it holds for continuous
functions. The functions $f$ for which it holds form a vector space that contains the pointwise
limits of its uniformly bounded sequences, by the dominated convergence theorem. So the
assertion follows from {prf:ref}`lem-bounded-baire`.

(3) For $f\in C(X)$ the function $t\mapsto\nu_{p(t)}(f)$ is by (2) a Borel function on the
compact sets on which $p$ is continuous, so it is $\mu$-measurable, and $\nu\in M^+(X)$ is well
defined. Let $c$ be a continuous convex function on $X$. By {prf:ref}`thm-mokobodzki` it is
enough that $\nu(\hat c)\leq\nu(c)$. Let $M=\sup|c|$, and let $\mathcal{D}$ be the set of the
functions $\min(M,a_1,\dots,a_n)$, where $n\geq0$ and $a_i\in A(X)$ with $a_i\geq c$. They are
continuous and concave, $\mathcal{D}$ is directed downwards, and its pointwise infimum is
$\hat c$. For $u\in\mathcal{D}$ we have $-M\leq c\leq u\leq M$ and, since
$\delta_{p(t)}\prec\nu_{p(t)}$ by {prf:ref}`lem-choquet-order`(1) and $-u$ is convex,
$\nu_{p(t)}(u)\leq u(p(t))$. So for a compact set $C$ as in the assumption

$$
\nu(\hat c)\leq\nu(u)\leq\int_Ku(p(t))\,d\mu(t)\leq\int_Cu(p(t))\,d\mu(t)+M\varepsilon.
$$

The functions $u\circ p$ are continuous on $C$. By {prf:ref}`lem-regular-measures`(1), applied
to the space $C$, the infimum of the integrals on the right over $u\in\mathcal{D}$ is the
integral of $\hat c\circ p$. Hence

$$
\nu(\hat c)\leq\int_C\hat c(p(t))\,d\mu(t)+M\varepsilon\leq\int_K\hat c(p(t))\,d\mu(t)+2M\varepsilon=\nu(c)+2M\varepsilon
$$

by (1), and $\varepsilon$ is arbitrary.
:::

:::{prf:lemma}
:label: lem-canonical-lift

Let $H$ be a simplicial subspace of $C(K,\mathbb{F})$.

1. The function $r$ is lower semicontinuous, and $p(t)=\varphi(t)/r(t)$ defines a Borel map
   $p$ from the open set $\{r>0\}$ to $X$.
2. If $r(t)>0$, there is exactly one $\lambda_t\in P(S_{\mathbb{F}}\times K)$ with

   $$
   \omega_t(f)=r(t)\int_{S_{\mathbb{F}}\times K}\alpha f(s)\,d\lambda_t(\alpha,s)\qquad(f\in C(K,\mathbb{F})).
   $$

   It also satisfies $|\omega_t|(f)=r(t)\int f(s)\,d\lambda_t(\alpha,s)$ for
   $f\in C(K,\mathbb{F})$.
3. If $r(t)>0$, then $\nu_t=\theta_*\lambda_t$ is the only maximal probability measure on $X$
   with barycentre $p(t)$.

See Lemma 6.2 of {cite}`LupiniBoundaryMeasures2026`, and compare Lemmas 3.6
and 3.8 of {cite}`KalendaSpurny2025`.
:::

:::{prf:proof}
(1) The function $r$ is the supremum of the continuous functions $|h|$ with $h\in H$ and
$\|h\|\leq1$. The map $(x,t)\mapsto x\varphi(t)$ from $\mathbb{R}\times K$ to $H^*$ with the
weak* topology is continuous. Let $U$ be a weak* open subset of $H^*$. Since $\mathbb{R}$ has a
countable base, the set $\{(x,t):x\varphi(t)\in U\}$ is a countable union of products
$V_n\times O_n$ of open sets. So the set of the $t$ with $r(t)>0$ and $p(t)\in U$ is the union
of the Borel sets $\{t\in O_n:r(t)>0,\ 1/r(t)\in V_n\}$.

(2) The measure $\omega_t/r(t)$ has norm one, and the assertions follow from
{prf:ref}`lem-phase-lift`(4).

(3) By {prf:ref}`lem-phase-lift`(1) the barycentre of $\nu_t$ takes the value
$\omega_t(h)/r(t)=h(t)/r(t)$ at $h\in H$, so it is $p(t)$. By (2) the image of $\lambda_t$ under
the projection to $K$ is $|\omega_t|/r(t)$. As $\omega_t$ is an $H$-boundary measure, $\nu_t$ is
maximal by {prf:ref}`lem-phase-lift`(2). Let $\nu$ be another maximal probability measure with
barycentre $p(t)$. It is carried by $\theta(S_{\mathbb{F}}\times K)$ by
{prf:ref}`thm-choquet-bishop-de-leeuw`(3) and {prf:ref}`lem-phase-map`(2), so
$\nu=\theta_*\lambda$ for some $\lambda\in P(S_{\mathbb{F}}\times K)$ by
{prf:ref}`lem-phase-map`(3). Since $\|p(t)\|=1$, {prf:ref}`lem-phase-lift`(3) shows that
$\mu(f)=\int\alpha f(s)\,d\lambda(\alpha,s)$ is an $H$-boundary measure in $M_{p(t)}(H)$. So
$r(t)\mu$ is an $H$-boundary measure in $M_{\varphi(t)}(H)$, that is, $r(t)\mu=\omega_t$. By
(2), $\lambda=\lambda_t$.
:::

For $\alpha\in S_{\mathbb{F}}$ the map $y\mapsto\alpha y$ is an affine homeomorphism of $X$. So
if $r(t)>0$, then the image of $\nu_t$ under this map is the only maximal probability measure
with barycentre $\alpha p(t)$, by {prf:ref}`prop-maximal-measures`(5).

(sec-universal-dilations)=
## Universal measurability of the dilations

The total dilation can be computed from the signed one and vice versa, by means of functions
$h\in H$ with $\|h\|\leq1$ for which $|h(t)|$ is close to $r(t)$.

:::{prf:lemma}
:label: lem-dilation-recovery

Let $H$ be a simplicial subspace of $C(K,\mathbb{F})$.

1. Let $f$ be a bounded universally measurable function on $K$, $h\in H$ with $\|h\|\leq1$,
   $t\in K$, and $u\in S_{\mathbb{F}}$ with $h(t)=u|h(t)|$. Then each of the numbers
   $|\tilde Df(t)-\bar uD(fh)(t)|$ and $|Df(t)-u\tilde D(f\bar h)(t)|$ is at most

   $$
   \sup|f|\,\sqrt{2r(t)(r(t)-|h(t)|)}.
   $$
2. For every $\mu\in P(K)$ there is a sequence $(h_n)$ in $H$ with $\|h_n\|\leq1$ such that
   $\sup_n|h_n|=r$ almost everywhere for $\mu$. If $r$ is a Baire function, there is such a
   sequence with $\sup_n|h_n|=r$ everywhere.

This is Lemma 6.1 of {cite}`LupiniBoundaryMeasures2026`.
:::

:::{prf:proof}
(1) Let $d\omega_t=a\,d|\omega_t|$ with $|a|=1$. Since $\omega_t(h)=h(t)$,

$$
\int|1-\bar uah|^2\,d|\omega_t|\leq2r(t)-2\operatorname{Re}\Bigl(\bar u\int ah\,d|\omega_t|\Bigr)=2(r(t)-|h(t)|).
$$

The first number is the modulus of $\int f(1-\bar uah)\,d|\omega_t|$, and the second one that of
$\int f(a-u\bar h)\,d|\omega_t|$, where $|a-u\bar h|=|1-\bar uah|$. So the estimate follows from
the Cauchy–Schwarz inequality.

(2) The functions $\max_{h\in E}|h|$, where $E$ runs through the nonempty finite subsets of the
unit ball of $H$, are directed upwards with supremum $r$. By {prf:ref}`lem-regular-measures`(1)
the supremum of their integrals is $\mu(r)$, so there are sets $E_n$ for which the integrals
converge to $\mu(r)$. The union of the sets $E_n$ is countable, and it has the first property.
If $r$ is a Baire function, then for every rational number $q\geq0$ the Baire set $\{r>q\}$ is
Lindelöf by {prf:ref}`lem-lindelof-carrier`(1). It is covered by the open sets $\{|h|>q\}$
with $h\in H$ and $\|h\|\leq1$, so countably many of them cover it. The functions $h$ that one
needs for all $q$ have the second property.
:::

If the dilations of the continuous functions are universally measurable, one can also apply them
to measures.

:::{prf:proposition} Dilations of measures
:label: prop-dilation-measures

Let $H$ be a simplicial subspace of $C(K,\mathbb{F})$ such that $Df$ and $\tilde Df$ are
universally measurable for every $f\in C(K,\mathbb{F})$. For every $\mu\in M(K,\mathbb{F})$
there are unique measures $D^*\mu$ and $\tilde D^*\mu$ in $M(K,\mathbb{F})$ with

$$
(D^*\mu)(f)=\mu(Df),\qquad(\tilde D^*\mu)(f)=\mu(\tilde Df)\qquad(f\in C(K,\mathbb{F})).
$$

They have the following properties.

1. The maps $D^*$ and $\tilde D^*$ are linear, $|D^*\mu|\leq\tilde D^*|\mu|$ and
   $|\tilde D^*\mu|\leq\tilde D^*|\mu|$, and $\|\tilde D^*|\mu|\|\leq\|\mu\|$.
2. If $f$ is a bounded Baire function, then $Df$ and $\tilde Df$ are universally measurable
   and the two formulas hold for $f$.
3. $D^*\mu$ and $\tilde D^*\mu$ are $H$-boundary measures.
4. $(D^*\mu)(f)=\mu(f)$ for all $f\in A_c(H)$. If $t\in K$ and $\mu\in M_{\varphi(t)}(H)$,
   then $D^*\mu=\omega_t$.

See Proposition 6.4 of {cite}`LupiniBoundaryMeasures2026`. If $K$ is metrizable or $\theta$ is
injective, the proposition is due to Kalenda and Spurný (Theorems 7.6
and 7.8 of {cite}`KalendaSpurny2025`).
:::

:::{prf:proof}
(1) Since $|Df|\leq\tilde D|f|\leq\sup|f|$, the two formulas define bounded linear functionals
on $C(K,\mathbb{F})$. Moreover $|\mu(Df)|\leq|\mu|(\tilde D|f|)=(\tilde D^*|\mu|)(|f|)$, and the
same holds for $\tilde Df$. This gives the two inequalities between measures. The last one is
clear, since $\tilde D1=r\leq1$.

(2) The bounded universally measurable functions $f$ for which $Df$ and $\tilde Df$ are
universally measurable and the formulas hold form a vector space that contains the pointwise
limits of its uniformly bounded sequences, by the dominated convergence theorem. So we can apply
{prf:ref}`lem-bounded-baire`.

(3) By (1) and {prf:ref}`prop-maximal-measures`(2) it is enough that $\tilde D^*\mu$ is
an $H$-boundary measure for $\mu\in M^+(K)$. Let $\sigma\in M^+(K)$ be the measure with density
$r$ with respect to $\mu$. Extend the map $p$ of {prf:ref}`lem-canonical-lift`(1) to $K$ by
giving it on $\{r=0\}$ a fixed value in $\operatorname{ext}X$, which is not empty by
{prf:ref}`thm-krein-milman`. By {prf:ref}`lem-canonical-lift`(3) and
{prf:ref}`thm-bauer-extreme-points` every value of $p$ is the barycentre of exactly one
maximal probability measure. Let $\varepsilon>0$. Since $\sigma(\{r=0\})=0$, there is by Lusin's
theorem a compact set $C\subseteq\{r>0\}$ with $\sigma(K\setminus C)\leq\varepsilon$ on which
$r$ is continuous, and then $p$ is continuous on $C$. So by {prf:ref}`lem-unique-maximal`(3)
the formula

$$
\nu(c)=\int_{\{r>0\}}r(t)\,\nu_t(c)\,d\mu(t)\qquad(c\in C(X))
$$

defines a maximal measure $\nu$ on $X$. Let $c\in C(X)$ be invariant in the sense of
{prf:ref}`lem-invariant-maximality`. Then

$$
\begin{aligned}
r(t)\,\nu_t(c)&=r(t)\int c(\alpha\varphi(s))\,d\lambda_t(\alpha,s)\\
&=r(t)\int c(\varphi(s))\,d\lambda_t(\alpha,s)=|\omega_t|(c\circ\varphi)=\tilde D(c\circ\varphi)(t)
\end{aligned}
$$

if $r(t)>0$, and $\tilde D(c\circ\varphi)(t)=0$ if $r(t)=0$. So
$\nu(c)=\mu(\tilde D(c\circ\varphi))=(\varphi_*\tilde D^*\mu)(c)$. By
{prf:ref}`lem-invariant-maximality`(1) the measure $\varphi_*\tilde D^*\mu$ is maximal.

(4) The first statement holds because $Df=f$ for $f\in A_c(H)$. Let $\mu\in M_{\varphi(t)}(H)$.
Then $(D^*\mu)(h)=\mu(h)=h(t)$ for $h\in H$, and $\|D^*\mu\|\leq\|\mu\|=\|\varphi(t)\|$. So
$D^*\mu$ is an $H$-boundary measure in $M_{\varphi(t)}(H)$.
:::

:::{prf:theorem} Lupini
:label: thm-dilation-measurability

Let $H$ be a simplicial subspace of $C(K,\mathbb{F})$. The following are equivalent:

1. $Df$ is universally measurable for every $f\in C(K,\mathbb{F})$;
2. $\tilde Df$ is universally measurable for every $f\in C(K,\mathbb{F})$;
3. $Df$ is $H$-affine for every $f\in C(K,\mathbb{F})$.

In this case $\tilde Df$ is universally measurable and $Df$ is $H$-affine for every bounded
Baire function $f$ on $K$ (Theorem 1.6 of {cite}`LupiniBoundaryMeasures2026`).
:::

:::{prf:proof}
Let $f\in C(K,\mathbb{F})$ and $\mu\in P(K)$, and let $(h_j)$ be a sequence as in the first
statement of {prf:ref}`lem-dilation-recovery`(2). Let $K_0$ be the Borel set on which
$\sup_j|h_j|=r$. For $t\in K_0$ and $n\geq1$ let $j_n(t)$ be the least $j$ with
$|h_j(t)|>r(t)-1/n$, and let $u_j(t)\in S_{\mathbb{F}}$ be the number with
$h_j(t)=u_j(t)|h_j(t)|$, where $u_j(t)=1$ if $h_j(t)=0$. These are Borel functions on $K_0$.
With $j=j_n(t)$, {prf:ref}`lem-dilation-recovery`(1) gives

$$
\begin{aligned}
|\tilde Df(t)-\overline{u_j(t)}\,D(fh_j)(t)|&\leq\sup|f|\,\sqrt{2/n},\\
|Df(t)-u_j(t)\,\tilde D(f\bar h_j)(t)|&\leq\sup|f|\,\sqrt{2/n}.
\end{aligned}
$$

If (1) holds, then $t\mapsto\overline{u_j(t)}\,D(fh_j)(t)$ with $j=j_n(t)$ is $\mu$-measurable
on $K_0$, so its limit $\tilde Df$ is $\mu$-measurable. As $\mu$ is arbitrary, (2) follows, and
in the same way (2) implies (1). Clearly (3) implies (1). If (1) and (2) hold,
$\mu\in M_{\varphi(t)}(H)$ and $f$ is a bounded Baire function, then $Df$ and $\tilde Df$ are
universally measurable and $\mu(Df)=(D^*\mu)(f)=\omega_t(f)=Df(t)$ by
{prf:ref}`prop-dilation-measures`. So $Df$ is $H$-affine.
:::

(sec-borel-dilations)=
## Borel dilations

For Borel functions one implication remains true without further assumptions. The proof uses the
following lemma on compact spaces.

:::{prf:lemma}
:label: lem-borel-fibres

Let $A$ and $B$ be compact Hausdorff spaces and $f\colon A\to\mathbb{F}$ a bounded Borel
function.

1. The function $\tau\mapsto\tau(f)$ on $P(A)$ is a Borel function.
2. Let $q\colon A\to B$ be continuous and surjective. There is a Borel function
   $b\colon B\to\mathbb{F}$ with $b(y)\in f(q^{-1}(y))$ for every $y\in B$. So if $f$ is constant
   on $q^{-1}(y)$, then $b(y)$ is the value of $f$ there.

See Lemmas 7.1 and 7.2 of {cite}`LupiniBoundaryMeasures2026`. If $f$ is constant on all sets
$q^{-1}(y)$, then (2) follows from a theorem of Holický and Spurný
(Theorem 10 of {cite}`HolickySpurny2003`).
:::

:::{prf:proof}
(1) If $U\subseteq A$ is open, then $\tau(U)$ is the supremum of the numbers $\tau(v)$ for the
$v\in C(A)$ with $0\leq v\leq1$ that vanish outside $U$, since $\tau$ is regular. So
$\tau\mapsto\tau(U)$ is lower semicontinuous. The set of the Borel sets $E\subseteq A$ for which
$\tau\mapsto\tau(E)$ is a Borel function contains the complements of its elements and the
countable unions of its disjoint elements. The open sets are closed under finite intersections,
so all Borel sets have the property. Now approximate $f$ uniformly by linear combinations of
indicator functions.

(2) Every Borel set is in the $\sigma$-algebra generated by countably many closed sets. So there
are closed sets $C_1,C_2,\dots$ in $A$ such that $f$ is measurable for the $\sigma$-algebra that
they generate. Let $c\colon A\to\{0,1\}^{\mathbb{N}}$ be the map whose coordinates are the
indicator functions of the sets $C_n$. Then $f=F\circ c$ for a Borel function
$F\colon\{0,1\}^{\mathbb{N}}\to\mathbb{F}$. Let $y\in B$. We define
$d(y)\in\{0,1\}^{\mathbb{N}}$ recursively. Let $d(y)_n=1$ if $C_n$ meets the intersection of
$q^{-1}(y)$ and the sets $C_m$ with $m<n$ and $d(y)_m=1$, and let $d(y)_n=0$ otherwise. By
compactness there is a point $x\in q^{-1}(y)$ that is in all sets $C_n$ with $d(y)_n=1$, and by
construction it is not in any of the others. So $c(x)=d(y)$, and $b(y)=F(d(y))=f(x)$. The map
$d$ is a Borel map. Indeed, on the set of the $y$ with given $d(y)_1,\dots,d(y)_{n-1}$ the
condition $d(y)_n=1$ says that $y$ belongs to the image under $q$ of a finite intersection of
the sets $C_m$, and this image is compact.
:::

By {prf:ref}`prop-maximal-measures`(1) and (2) the $H$-boundary measures form a linear
subspace of $M(K,\mathbb{F})$ for every separating subspace $H$, since
$|x\mu+y\nu|\leq|x||\mu|+|y||\nu|$ for $x,y\in\mathbb{F}$ and $\mu,\nu\in M(K,\mathbb{F})$.

:::{prf:lemma}
:label: lem-weighted-lift

Let $H$ be a simplicial subspace of $C(K,\mathbb{F})$. For $w\in C(X,\mathbb{F})$ and
$\tau\in P(S_{\mathbb{F}}\times K)$ let $\tau^w\in M(K,\mathbb{F})$ be the measure

$$
\tau^w(f)=\int_{S_{\mathbb{F}}\times K}\alpha\,w(\alpha\varphi(s))f(s)\,d\tau(\alpha,s)\qquad(f\in C(K,\mathbb{F})).
$$

Let $t\in K$ with $r(t)>0$, $w\in A(X)$ with $0\leq w\leq1$, and $z(h)=\lambda_t^w(h)$ for
$h\in H$.

1. $\|z\|=\|\lambda_t^w\|=w(p(t))$, and $\lambda_t^w$ is the only $H$-boundary measure in
   $M_z(H)$.
2. Let $\tau\in P(S_{\mathbb{F}}\times K)$ be such that $\theta_*\tau$ has barycentre $p(t)$
   and $(\theta_*\tau)(w^2)=\widehat{w^2}(p(t))$. Then $\tau^w(h)=z(h)$ for all $h\in H$, and
   $\|\tau^w\|\leq w(p(t))$.

This is Lemma 7.3 of {cite}`LupiniBoundaryMeasures2026`.
:::

:::{prf:proof}
(1) Clearly $\|\lambda_t^w\|\leq\int w\circ\theta\,d\lambda_t=\nu_t(w)=w(p(t))$, and similarly
$\|\lambda_t^{1-w}\|\leq1-w(p(t))$. The sum of $\lambda_t^w$ and $\lambda_t^{1-w}$ is
$\omega_t/r(t)$, which represents the functional $p(t)$ of norm one. So

$$
1\leq\|z\|+\|\lambda_t^{1-w}\|\leq\|z\|+1-w(p(t)),
$$

and $w(p(t))\leq\|z\|\leq\|\lambda_t^w\|\leq w(p(t))$. By {prf:ref}`lem-canonical-lift`(2),
$|\lambda_t^w|$ and $|\lambda_t^{1-w}|$ are at most $|\omega_t|/r(t)$, so by
{prf:ref}`prop-maximal-measures`(2) these are $H$-boundary measures. Let $\mu$ be an
$H$-boundary measure in $M_z(H)$. Then $\mu+\lambda_t^{1-w}$ is an $H$-boundary measure. It
represents $p(t)$, and its norm is at most one. So $r(t)(\mu+\lambda_t^{1-w})=\omega_t$ and
$\mu=\lambda_t^w$.

(2) Let $\rho=\theta_*\tau$. By {prf:ref}`lem-unique-maximal`(1) and the assumption,
$\rho\prec\nu_t$ and $\nu_t(w^2)=\widehat{w^2}(p(t))=\rho(w^2)$. Let $a\in A(X)$. For every
$x\in\mathbb{R}$ the function $(w+xa)^2$ is convex, so

$$
0\leq(\nu_t-\rho)((w+xa)^2)=2x(\nu_t-\rho)(wa)+x^2(\nu_t-\rho)(a^2).
$$

Hence $\nu_t(wa)=\rho(wa)$. We apply this to the real and the imaginary part of the function
$y\mapsto y(h)$, where $h\in H$, and get
$\tau^w(h)=\int w(y)y(h)\,d\rho(y)=\int w(y)y(h)\,d\nu_t(y)=\lambda_t^w(h)$. Finally
$\|\tau^w\|\leq\rho(w)=w(p(t))$.
:::

:::{prf:theorem} Lupini
:label: thm-signed-to-total

Let $H$ be a simplicial subspace of $C(K,\mathbb{F})$.

1. If $Df$ is a Borel function for every $f\in C(K,\mathbb{F})$, then $Df$ and $\tilde Df$
   are Borel functions for every bounded Baire function $f$ on $K$.
2. If $\tilde Df$ is a Borel function for every $f\in C(K,\mathbb{F})$ and $r$ is a Baire
   function, then $Df$ and $\tilde Df$ are Borel functions for every bounded Baire function $f$ on
   $K$.

See Theorems 1.6 and 1.8 and Proposition 7.4 of {cite}`LupiniBoundaryMeasures2026`.
:::

:::{prf:proof}
In both parts it is enough to consider $f\in C(K,\mathbb{F})$, by {prf:ref}`lem-bounded-baire`.
For (2) choose a sequence $(h_j)$ as in the second statement of
{prf:ref}`lem-dilation-recovery`(2). Then the set $K_0$ in the proof of
{prf:ref}`thm-dilation-measurability` is $K$, and that proof shows that $Df$ is a limit of
Borel functions.

(1) By {prf:ref}`thm-dilation-measurability` we can use
{prf:ref}`prop-dilation-measures`. Let $g\in C(K,\mathbb{F})$ and $w\in A(X)$ with
$0\leq w\leq1$. We show first that the function

$$
G_w(t)=r(t)\,\lambda_t^w(g)\quad\text{if }r(t)>0,\qquad G_w(t)=0\quad\text{if }r(t)=0
$$

is a Borel function on $K$. Let $A=P(S_{\mathbb{F}}\times K)$, let
$q\colon A\to X\times\mathbb{R}$ be the map that sends $\tau$ to the pair of the barycentre of
$\theta_*\tau$ and $(\theta_*\tau)(w^2)$, which is continuous by
{prf:ref}`thm-barycentre`(2), and let $B=q(A)$. Let

$$
\Phi(\tau)=\int_{S_{\mathbb{F}}\times K}\alpha\,w(\alpha\varphi(s))\,Dg(s)\,d\tau(\alpha,s)=\tau^w(Dg)\qquad(\tau\in A).
$$

By {prf:ref}`lem-borel-fibres`(1) this is a bounded Borel function, since $Dg$ is one. For
$t\in K$ with $r(t)>0$ let $P(t)$ be the pair of $p(t)$ and $\widehat{w^2}(p(t))$. Then
$P(t)=q(\lambda_t)$ by {prf:ref}`lem-canonical-lift`(3) and {prf:ref}`lem-unique-maximal`(1).
Let $\tau$ be any element of $A$ with $q(\tau)=P(t)$, and let $z$ be the restriction of
$\lambda_t^w$ to $H$. By {prf:ref}`lem-weighted-lift`(2) the measure $\tau^w$ agrees with $z$
on $H$, and its norm is at most $w(p(t))=\|z\|$. By {prf:ref}`prop-dilation-measures` the
same is true for $D^*\tau^w$, and this is an $H$-boundary measure. So it is equal to
$\lambda_t^w$ by {prf:ref}`lem-weighted-lift`(1), and

$$
\Phi(\tau)=\tau^w(Dg)=(D^*\tau^w)(g)=\lambda_t^w(g).
$$

So $\Phi$ is constant on $q^{-1}(P(t))$. Let $b\colon B\to\mathbb{F}$ be a Borel function for
$\Phi$ and $q$ as in {prf:ref}`lem-borel-fibres`(2). Then $G_w(t)=r(t)\,b(P(t))$ if $r(t)>0$.
The map $P$ is a Borel map from $\{r>0\}$ to $B$, since $p$ is a Borel map, $\widehat{w^2}$ is
upper semicontinuous, and $\mathbb{R}$ has a countable base. So $G_w$ is a Borel function.

The measure $\lambda_t^w$ is defined for all $w\in C(X,\mathbb{F})$ and depends linearly on $w$.
So $G_w$, defined by the same formula, is also a Borel function if $w$ is a linear combination
of functions in $A(X)$ with coefficients in $\mathbb{F}$. If $h\in H$ and
$w(y)=\overline{y(h)}$, then $\alpha w(\alpha\varphi(s))=\overline{h(s)}$ for
$\alpha\in S_{\mathbb{F}}$ and $s\in K$, so

$$
G_w(t)=r(t)\int\overline{h(s)}\,g(s)\,d\lambda_t(\alpha,s)=\tilde D(g\bar h)(t)
$$

by {prf:ref}`lem-canonical-lift`(2). Hence $\tilde D(g\bar h)$ is a Borel function for all
$g\in C(K,\mathbb{F})$ and $h\in H$.

Let $N=\{r=0\}$, the set on which all functions in $H$ vanish. Since $H$ separates the points of
$K$, it has at most one point. Let $f\in C(K,\mathbb{F})$ vanish on $N$, and let
$\varepsilon>0$. The compact set $\{|f|\geq\varepsilon\}$ is covered by finitely many sets
$\{h_j\neq0\}$ with $h_j\in H$. Let $a=\sum_j|h_j|^2$ and $\eta>0$. Then $fa/(a+\eta)$ is the
sum of the functions $(fh_j/(a+\eta))\bar h_j$, and

$$
\Bigl|f-\frac{fa}{a+\eta}\Bigr|=\frac{\eta|f|}{a+\eta}\leq\varepsilon
$$

if $\eta$ is small enough. So $\tilde Df$ is a uniform limit of Borel functions. If
$N=\emptyset$, this completes the proof. If $N=\{z_0\}$, then
$\tilde Df=\tilde D(f-f(z_0))+f(z_0)r$ for every $f\in C(K,\mathbb{F})$, and $r$ is a Borel
function.
:::

In (2) the assumption on $r$ cannot be omitted; see {prf:ref}`thm-total-not-signed`.

(sec-dilations-theta)=
## A condition for Borel dilations

Kalenda and Spurný proved that the dilations of continuous functions are Borel functions if
$K$ is metrizable and if $\theta$ is injective, and they asked for a common generalisation of
the two cases (Theorems 7.6 and 7.8 and Section 8 of {cite}`KalendaSpurny2025`). The condition of
{prf:ref}`prop-lindelof-pseudosupport` is such a generalisation. We use that continuous
functions on Lindelöf subspaces can be extended to Baire functions.

:::{prf:lemma}
:label: lem-lindelof-extension

Let $T$ be a compact Hausdorff space, $Z\subseteq T$ a Lindelöf subspace and
$u\colon Z\to\mathbb{F}$ a bounded continuous function. There is a bounded Baire function $U$ on
$T$ that agrees with $u$ on $Z$ (Lemma 8.1 of {cite}`LupiniBoundaryMeasures2026`). Compare
Proposition 4(c) of {cite}`KalendaSpurny2005`.
:::

:::{prf:proof}
We may suppose that $u$ is real, and $|u|\leq M$ with $M\in\mathbb{Q}$. Let $q\in\mathbb{Q}$.
The set $Z_q=\{u>q\}$ is the union of the closed subsets $\{u\geq q+1/n\}$ of $Z$, so it is
Lindelöf. As $Z_q$ is open in $Z$, for every $z\in Z_q$ there is $f\in C(T)$ with $f(z)\neq0$
that vanishes on $Z\setminus Z_q$. Countably many of the sets $\{f\neq0\}$ cover $Z_q$. Their
union $V_q$ is an open Baire set with $V_q\cap Z=Z_q$. Let $U(t)$ be the supremum of the set
that consists of $-M$ and of the $q\in\mathbb{Q}$ with $|q|\leq M$ and $t\in V_q$. For
$-M\leq x<M$ the set $\{U>x\}$ is the union of the sets $V_q$ with $x<q\leq M$. So $U$ is a
Baire function, and $U=u$ on $Z$.
:::

:::{prf:lemma}
:label: lem-baire-lift

Let $H$ be a separating subspace of $C(K,\mathbb{F})$. Suppose that there is a Lindelöf set
$Z$ with $\operatorname{ext}X\subseteq Z\subseteq\theta(S_{\mathbb{F}}\times K)$ such that
$\theta^{-1}(z)$ has exactly one element for every $z\in Z$. For every
$u\in C(S_{\mathbb{F}}\times K,\mathbb{F})$ there is a bounded Baire function $U$ on $X$ such
that $U\circ\theta=u$ almost everywhere for every $\lambda\in P(S_{\mathbb{F}}\times K)$ for
which $\theta_*\lambda$ is maximal (Lemma 8.2 of {cite}`LupiniBoundaryMeasures2026`).
:::

:::{prf:proof}
The map $\theta$ is closed, so its restriction to $\theta^{-1}(Z)$ is a homeomorphism onto $Z$.
By {prf:ref}`lem-lindelof-extension` there is a bounded Baire function $U$ on $X$ with
$U(\theta(x))=u(x)$ for all $x\in\theta^{-1}(Z)$. Let $\lambda$ be as in the statement, and let
$F$ be a compact subset of the Borel set $\{U\circ\theta\neq u\}$. Then $\theta(F)$ is a compact
set disjoint from $Z$, so $\lambda(F)\leq(\theta_*\lambda)(\theta(F))=0$ by
{prf:ref}`lem-lindelof-carrier`(2). Since $\lambda$ is regular, $U\circ\theta=u$ almost
everywhere.
:::

:::{prf:theorem} Lupini
:label: thm-regular-dilations

Let $H$ be a simplicial subspace of $C(K,\mathbb{F})$. Suppose that there is a Lindelöf set
$Z$ with $\operatorname{ext}X\subseteq Z\subseteq\theta(S_{\mathbb{F}}\times K)$ such that
$\theta^{-1}(z)$ has exactly one element for every $z\in Z$.

1. For every bounded Baire function $f$ on $K$ the functions $Df$ and $\tilde Df$ are Borel
   functions, $Df$ is $H$-affine, $D(Df)=Df$ and $\tilde D(\tilde Df)=\tilde Df$.
2. The maps $D^*$ and $\tilde D^*$ of {prf:ref}`prop-dilation-measures` are
   projections of $M(K,\mathbb{F})$ onto the subspace of the $H$-boundary measures. So for
   $\mu\in M(K,\mathbb{F})$ each of the equations $D^*\mu=\mu$ and $\tilde D^*\mu=\mu$ holds if and
   only if $\mu$ is an $H$-boundary measure.

This is Theorem 1.9 of {cite}`LupiniBoundaryMeasures2026`. For injective $\theta$ it is due to
Kalenda and Spurný (Theorem 7.8 of {cite}`KalendaSpurny2025`).
:::

:::{prf:proof}
For $f\in C(K,\mathbb{F})$ let $U_f$ and $V_f$ be bounded Baire functions on $X$ as in
{prf:ref}`lem-baire-lift` for the functions $u(\alpha,s)=\alpha f(s)$ and $u(\alpha,s)=f(s)$.
If $r(t)>0$, then $\theta_*\lambda_t=\nu_t$ is maximal, so by {prf:ref}`lem-canonical-lift`

$$
Df(t)=r(t)\,\nu_t(U_f),\qquad\tilde Df(t)=r(t)\,\nu_t(V_f).
$$

By {prf:ref}`lem-unique-maximal`(2) and {prf:ref}`lem-canonical-lift`(1) these are Borel
functions on $\{r>0\}$, and on $\{r=0\}$ both dilations vanish. So $Df$ and $\tilde Df$ are
Borel functions, first for continuous $f$ and then by {prf:ref}`lem-bounded-baire` for all
bounded Baire functions $f$. By {prf:ref}`thm-dilation-measurability`, $Df$ is $H$-affine.

By {prf:ref}`prop-dilation-measures` the values of $D^*$ and $\tilde D^*$ are
$H$-boundary measures. Let $\mu\neq0$ be an $H$-boundary measure. We show that

$$
Df=f=\tilde Df\quad\text{almost everywhere for }|\mu|\text{, for every }f\in C(K,\mathbb{F}).
$$

Then $(D^*\mu)(f)=\mu(Df)=\mu(f)$ and likewise $\tilde D^*\mu=\mu$, and (2) follows. We may
suppose that $\|\mu\|=1$. Since $\operatorname{ext}X$ is not empty, the assumption on $Z$
excludes $H=0$. The measure $\varphi_*|\mu|$ is maximal, so $r=1$ almost everywhere by
{prf:ref}`lem-maximal-norm-one`. If $c$ is a continuous convex function on $X$, then
$\hat c\circ\varphi=c\circ\varphi$ almost everywhere by {prf:ref}`thm-mokobodzki`, that is,
$\nu_t(c)=c(\varphi(t))$ for almost every $t$ by {prf:ref}`lem-unique-maximal`(1). By
{prf:ref}`lem-affine-separation`(1) this extends to $c\in C(X)$, and by
{prf:ref}`lem-bounded-baire` to bounded Baire functions on $X$; the set of measure zero depends
on the function. Hence $Df(t)=\nu_t(U_f)=U_f(\varphi(t))$ for almost every $t$. Let $\lambda$ be
the image of $|\mu|$ under the map $t\mapsto(1,t)$ from $K$ to $S_{\mathbb{F}}\times K$. Then
$\theta_*\lambda=\varphi_*|\mu|$ is maximal, so $U_f(\varphi(t))=U_f(\theta(1,t))=f(t)$ for
almost every $t$ by {prf:ref}`lem-baire-lift`. In the same way $\tilde Df=f$ almost everywhere.

Finally let $f$ be a bounded Baire function and $t\in K$. By (2) and
{prf:ref}`prop-dilation-measures`(2),
$D(Df)(t)=\omega_t(Df)=(D^*\omega_t)(f)=\omega_t(f)=Df(t)$, and
$\tilde D(\tilde Df)(t)=|\omega_t|(\tilde Df)=(\tilde D^*|\omega_t|)(f)=\tilde Df(t)$, since
$\omega_t$ and $|\omega_t|$ are $H$-boundary measures.
:::

:::{prf:corollary}
:label: cor-collision-points

Let $H\neq0$ be a simplicial subspace of $C(K,\mathbb{F})$, and let $Q$ be the set of the points
$y\in\theta(S_{\mathbb{F}}\times K)$ for which $\theta^{-1}(y)$ has more than one element. The
conclusions of {prf:ref}`thm-regular-dilations` hold if $Q$ is contained in a Baire subset of
the compact space $\theta(S_{\mathbb{F}}\times K)$ that is disjoint from $\operatorname{ext}X$.
They also hold in each of the following cases:

1. $\theta$ is injective, in particular if $H$ contains the constants;
2. $K$ is metrizable;
3. $\operatorname{Ch}_H(K)$ is Lindelöf.

This is Corollary 8.4 of {cite}`LupiniBoundaryMeasures2026`. For (1) and (2) see Theorems 7.6
and 7.8 of {cite}`KalendaSpurny2025`.
:::

:::{prf:proof}
Let $Y=\theta(S_{\mathbb{F}}\times K)$. If $Q$ is contained in a Baire set $E\subseteq Y$ that
is disjoint from $\operatorname{ext}X$, then $Z=Y\setminus E$ is Lindelöf by
{prf:ref}`lem-lindelof-carrier`(1), and the assumption of {prf:ref}`thm-regular-dilations`
holds.

(1) If $\theta$ is injective, then $Q=\emptyset$. If $H$ contains the constant function $1$ and
$\alpha\varphi(s)=\beta\varphi(t)$, then $\alpha=\beta$ and $s=t$.

(2) Choose a metric $d$ on $S_{\mathbb{F}}\times K$. The set $Q$ is the union of the compact
sets $\{\theta(x):d(x,x')\geq1/n\text{ and }\theta(x)=\theta(x')\text{ for some }x'\}$. As $Y$
is metrizable, $Q$ is a Baire set, and it is disjoint from $\operatorname{ext}X$ by
{prf:ref}`lem-simplicial-choquet-boundary`(2).

(3) The product of the compact space $S_{\mathbb{F}}$ and $\operatorname{Ch}_H(K)$ is
Lindelöf, and so is its image $\operatorname{ext}X$ under $\theta$; see
{prf:ref}`lem-phase-map`(2). So we can take $Z=\operatorname{ext}X$, by
{prf:ref}`lem-simplicial-choquet-boundary`(2).
:::

(sec-dilations-porcupines)=
## Dilations on porcupines

We compute the dilations for the spaces $H_g$ of {prf:ref}`def-graph-porcupine`. Recall
that $L$ is a compact Hausdorff space, $\Gamma$ a closed subgroup of $S_{\mathbb{F}}$ and
$g\colon L\to\Gamma$ any function. For a bounded function $f$ on $K_g$ and $t\in L$ let

$$
m_f(t)=\tfrac12\bigl(f(t,g(t),1)+f(t,g(t),-1)\bigr)
$$

be the mean of $f$ at the two spikes over $t$.

:::{prf:proposition}
:label: prop-porcupine-simplicial

Let $L$, $\Gamma$ and $g$ be as in {prf:ref}`def-graph-porcupine`.

1. If $x$ is a spike, then $M_{\varphi(x)}(H_g)$ contains only the point mass at $x$, which
   is an $H_g$-boundary measure. If $x=(t,s,0)$, then $M_{\varphi(x)}(H_g)$ consists of the
   measures $\mu$ with
   $\mu(f)=s\int_\Gamma\overline{s'}f(t,s',0)\,d\lambda(s')+c\,s\,\overline{g(t)}\,m_f(t)$ for
   $f\in C(K_g,\mathbb{F})$, where $\lambda\in M^+(\Gamma)$, $c\geq0$ and $\lambda(\Gamma)+c=1$.
   Among them the only $H_g$-boundary measure is the one with $\lambda=0$.
2. $H_g$ is simplicial, and $A_c(H_g)=H_g$. If $f$ is a bounded universally measurable
   function on $K_g$, then

   $$
   Df(t,s,0)=s\,\overline{g(t)}\,m_f(t),\qquad\tilde Df(t,s,0)=m_f(t)
   $$

   for $t\in L$ and $s\in\Gamma$, and $Df=\tilde Df=f$ at the spikes. Moreover $\mu(Df)=Df(x)$ for
   all $x\in K_g$ and $\mu\in M_{\varphi(x)}(H_g)$.
3. If $f\in C(K_g,\mathbb{F})$, then $m_f(t)=f(t,g(t),0)$ for all but countably many
   $t\in L$.
4. Let $K_1$ and $H_1$ be the porcupine and the function space for the same space $L$, the
   trivial group and the constant function $1$. The formula $(Jh)(t,s,j)=s\,h(t,1,j)$ defines an
   isometric linear map $J$ of $H_1$ onto $H_g$.
5. Let $\alpha\in S_{\mathbb{F}}$ and $y=\theta(\alpha,x)$. If $x$ is a spike, then
   $(\alpha,x)$ is the only element of $\theta^{-1}(y)$. If $x=(t,s,0)$, then $\theta^{-1}(y)$
   consists of the pairs of $\alpha s\,\overline{s'}$ and $(t,s',0)$ for $s'\in\Gamma$.

For $\Gamma=\{1\}$ see Proposition 6.13 of {cite}`KalendaSpurny2025`, for $L=\Gamma=S_{\mathbb{C}}$
see Example 6.17 of {cite}`KalendaSpurny2025` and Section 11 of {cite}`LupiniBoundaryMeasures2026`,
and for $L=[0,1]$ and $\Gamma=\{1,-1\}$ see Sections 9
and 10 of {cite}`LupiniBoundaryMeasures2026`. For (3) compare
Proposition 14.1 of {cite}`KalendaRondosSpurny2025`, where the continuous functions and several
classes of measurable functions are described for $\Gamma=\{1\}$.
:::

:::{prf:proof}
We use the functions $h_u(t,s,j)=s\,u(t)$, $u\in C(L,\mathbb{F})$, and the function $v_t$ that
is $1$ at $(t,g(t),1)$, $-1$ at $(t,g(t),-1)$ and $0$ elsewhere. They are in $H_g$. By
{prf:ref}`prop-graph-porcupine`(2) every evaluation has norm one.

(1) Let $x=(t,g(t),j)$ be a spike. The function $h=\frac12(\overline{g(t)}\,h_1+j\,v_t)$ is $1$
at $x$, and $|h|\leq\frac12$ elsewhere. If $\mu\in M_{\varphi(x)}(H_g)$, then
$\|\mu\|=1=\mu(h)$, so $\mu$ is the point mass at $x$. It is an $H_g$-boundary measure by
{prf:ref}`prop-graph-porcupine`(4).

Let $x=(t,s,0)$ and $\mu\in M_{\varphi(x)}(H_g)$. Let $d\mu=a\,d|\mu|$ with $|a|=1$. As
$\mu(h_1)=s$ and $\|\mu\|=1$, we have $a(t',s',j)=s\,\overline{s'}$ almost everywhere. So
$\mu(h_u)=s\,u(t)$ says that $\int u(t')\,d|\mu|=u(t)$ for $u\in C(L,\mathbb{F})$, and $|\mu|$
is carried by the set of the points over $t$. Since $\mu(v_t)=v_t(x)=0$, the two spikes have the
same mass, and we write $c$ for the sum of their masses. So $\mu$ has the form in the statement,
where $\lambda$ is given by the restriction of $|\mu|$ to the base. Conversely such a measure
$\mu$ has norm one, and for $h\in H_g$ it takes the value
$s\,\lambda(\Gamma)h(t,1,0)+c\,s\,\overline{g(t)}\,h(t,g(t),0)=h(x)$. By
{prf:ref}`prop-graph-porcupine`(4) it is an $H_g$-boundary measure if and only if
$\lambda=0$.

(2) By (1), $H_g$ is simplicial, and the formulas for $Df$ and $\tilde Df$ hold. On
$\{t\}\times\Gamma\times\{0\}$ we have $Df(t,s',0)=s'\,\overline{g(t)}\,m_f(t)$, a continuous
function of $s'$. So $Df$ is integrable for every measure $\mu$ in (1). The mean of $Df=f$ at
the two spikes over $t$ is $m_f(t)$, so $\mu(Df)=s\,\overline{g(t)}\,m_f(t)=Df(x)$ for
$\mu\in M_{\varphi(x)}(H_g)$ and $x=(t,s,0)$. If $x$ is a spike, the equation is trivial.

Let $f\in A_c(H_g)$. The measure $s\,\delta_{(t,1,0)}$ is in $M_{\varphi(t,s,0)}(H_g)$, so
$f(t,s,0)=s\,f(t,1,0)$. The measure $\omega_x$ for $x=(t,g(t),0)$ gives $f(x)=m_f(t)$. So
$f\in H_g$.

(3) The function $f(t,s,j)-f(t,s,0)$ is continuous on $K_g$ and vanishes on the base. By
{prf:ref}`prop-graph-porcupine`(1) it is different from $0$ at countably many spikes
only.

(4) The map $q(t,s,j)=(t,1,j)$ from $K_g$ onto $K_1$ is continuous, since the preimage of a
basic neighbourhood of a point $(t,1,0)$ is a neighbourhood of every point $(t,s,0)$. So $Jh$ is
continuous, and one checks that it is in $H_g$ and that $\|Jh\|=\|h\|$. Let $k\in H_g$. The
continuous function $(t,s,j)\mapsto\bar s\,k(t,s,j)$ is constant on the fibres of $q$. As $q$ is
a closed map, it has the form $h\circ q$ with $h\in C(K_1,\mathbb{F})$. Then $h\in H_1$ and
$Jh=k$.

(5) Let $\alpha\varphi(x)=\beta\varphi(x')$ with $x=(t,s,j)$ and $x'=(t',s',j')$. The functions
$h_u$ give $\alpha s\,u(t)=\beta s'\,u(t')$ for all $u\in C(L,\mathbb{F})$, so $t=t'$ and
$\alpha s=\beta s'$. If $j\neq0$, then $s=g(t)$ and $\beta v_t(x')=\alpha v_t(x)=\alpha j\neq0$.
So $x'$ is a spike over $t$, $s'=g(t)$, $\alpha=\beta$ and $j=j'$. If $j=0$, then $j'=0$ by
symmetry. Conversely $\varphi(t,s,0)=s\,\overline{s'}\,\varphi(t,s',0)$.
:::

:::{prf:theorem} Lupini
:label: thm-porcupine-dilations

Let $L$, $\Gamma$ and $g$ be as in {prf:ref}`def-graph-porcupine`.

1. The following are equivalent: $g$ is a Borel function; $Df$ is a Borel function for every
   $f\in C(K_g,\mathbb{F})$; $\tilde Df$ is a Borel function for every $f\in C(K_g,\mathbb{F})$.
2. The following are equivalent: $g$ is universally measurable; $Df$ is universally
   measurable for every $f\in C(K_g,\mathbb{F})$; $\tilde Df$ is universally measurable for every
   $f\in C(K_g,\mathbb{F})$; $Df$ is $H_g$-affine for every $f\in C(K_g,\mathbb{F})$.

In (1) and (2) one can replace $C(K_g,\mathbb{F})$ by the set of the bounded Baire functions on
$K_g$. The preprint states this for $L=[0,1]$ and $\Gamma=\{1,-1\}$
(Theorem 10.2 of {cite}`LupiniBoundaryMeasures2026`).
:::

:::{prf:proof}
Let $e(t)=(t,1,0)$, a homeomorphism of $L$ onto a closed subset of $K_g$ by
{prf:ref}`prop-graph-porcupine`(1). By {prf:ref}`prop-porcupine-simplicial`(2),
$D1(e(t))=\overline{g(t)}$, and $\tilde Df(e(t))=g(t)$ for the continuous function $f(t,s,j)=s$.
So if $D1$ or this function $\tilde Df$ is a Borel function or universally measurable, then $g$
has the same property.

Conversely let $g$ be a Borel function, and let $f\in C(K_g,\mathbb{F})$. As $\Gamma$ has a
countable base, $t\mapsto(t,g(t))$ is a Borel map from $L$ to $L\times\Gamma$. So
$t\mapsto f(t,g(t),0)$ is a Borel function, and $m_f$ differs from it only on a countable set.
So $m_f$ is a Borel function, and $Df$ and $\tilde Df$ are Borel functions on the base of $K_g$.
On the open set of the spikes they are equal to $f$. This proves (1). The same argument applies
if $g$ is universally measurable, since for a universally measurable function $m$ on $L$ the
function $(t,s)\mapsto m(t)$ on $L\times\Gamma$ is universally measurable. This gives the
equivalence of the first three properties in (2), and the last one is equivalent to them by
{prf:ref}`thm-dilation-measurability`. The statement on bounded Baire functions follows from
{prf:ref}`lem-bounded-baire`.
:::

{prf:ref}`prop-porcupine-simplicial`(4) shows that for a given space $L$ all spaces $H_g$
are isometrically isomorphic. So the measurability of the dilations is not a property of the
Banach space $H$. It depends on the way in which $H$ is realised as a function space, as
simpliciality does (Section 8 of {cite}`KalendaSpurny2025`).

:::{prf:corollary} Lupini
:label: cor-nonmeasurable-dilations

For $\mathbb{F}=\mathbb{R}$ and for $\mathbb{F}=\mathbb{C}$ there are a nonmetrizable compact
Hausdorff space $K$, a closed simplicial subspace $H$ of $C(K,\mathbb{F})$ with $A_c(H)=H$ that
contains no constant function except $0$, and a function $f\in C(K,\mathbb{R})$ such that
neither $Df$ nor $\tilde Df$ is universally measurable. In particular $Df$ and $\tilde Df$ are
not Borel functions, and $Df$ is not $H$-affine (Theorem 1.5 of {cite}`LupiniBoundaryMeasures2026`).
:::

:::{prf:proof}
Let $L=[0,1]$ and $\Gamma=\{1,-1\}$, let $A\subseteq[0,1]$ be a set that is not Lebesgue
measurable, and let $g$ be $1$ on $A$ and $-1$ on its complement. Let $K=K_g$, $H=H_g$ and
$f(t,s,j)=\frac12(1+s)$. By {prf:ref}`prop-graph-porcupine`(2)
and {prf:ref}`prop-porcupine-simplicial`(2), $H$ has the stated properties, and the two dilations of
$f$ at $(t,1,0)$ are $g(t)m_f(t)$ and $m_f(t)$. Both numbers are $1$ if $t\in A$ and $0$ if
$t\notin A$. So the two dilations are not measurable for the image of Lebesgue measure under the
map $t\mapsto(t,1,0)$. By {prf:ref}`cor-collision-points`(2), $K$ is not metrizable.
:::

By the last statement of {prf:ref}`prop-porcupine-simplicial`(2), the function $Df$ in
the corollary still satisfies $\mu(Df)=Df(t)$ for all $t\in K$ and $\mu\in M_{\varphi(t)}(H)$.
So the only reason why it is not $H$-affine is that it is not universally measurable.

This answers a question of Kalenda and Spurný in the negative, who asked whether for
continuous $f$ the function $\tilde Df$ is a Borel function and whether for real scalars $Df$ is
a Borel function and $H$-affine (Question 7.10 of {cite}`KalendaSpurny2025`). They had found under
the Continuum Hypothesis a complex space for which $D1$ is not a Borel function
(Example 7.9 of {cite}`KalendaSpurny2025`). Their space is $H_g$ for $L=\Gamma=S_{\mathbb{C}}$ and a
certain function $g$, and by {prf:ref}`prop-porcupine-simplicial`(2) every function
$g\colon S_{\mathbb{C}}\to S_{\mathbb{C}}$ that is not a Borel function has this property. There
are two related constructions on porcupines for spaces with constants. Rondoš and Spurný
used a porcupine for a bounded continuous function on the set of the extreme points of a simplex
that has no affine Borel extension (Example 4.1 of {cite}`RondosSpurny2021`). Kraus used one for a
function space with constants for which the set of the points $t$ with a unique boundary measure
is not universally measurable (Example 4.1 and Remark 4.2(a) of {cite}`Kraus2011`).

The condition in {prf:ref}`thm-regular-dilations` is not necessary. If $L$ is uncountable and
$\Gamma\neq\{1\}$, then by {prf:ref}`prop-porcupine-simplicial`(5) the points
$y\in\theta(S_{\mathbb{F}}\times K_g)$ for which $\theta^{-1}(y)$ has exactly one element are
the points $\alpha\varphi(x)$, where $x$ is a spike, that is, the extreme points. So only
$Z=\operatorname{ext}X$ is possible. This set is not Lindelöf, since it is covered by its
disjoint open subsets $\{y\in\operatorname{ext}X:y(v_t)\neq0\}$, $t\in L$, where $v_t$ is the
function in the proof of {prf:ref}`prop-porcupine-simplicial`. But if $g$ is a Borel
function, then both dilations of every continuous function are Borel functions. The next example
shows that the condition can be satisfied if $K$ is not metrizable and $\theta$ is not
injective.

:::{prf:example}
:label: ex-one-extra-point

Let $K_1$ and $H_1$ be the porcupine and the function space for $L=[0,1]$, $\Gamma=\{1\}$ and
$g=1$, and let $x_0=(0,1,0)$. Let $K$ be the disjoint union of $K_1$ and a point $x_1$, and let

$$
H=\{h\in C(K,\mathbb{F}):h|_{K_1}\in H_1,\ h(x_1)=-h(x_0)\}.
$$

Then $H$ is a closed simplicial subspace of $C(K,\mathbb{F})$ with $A_c(H)=H$ that contains no
constant function except $0$, $K$ is not metrizable, $\theta$ is not injective, and the
condition in {prf:ref}`cor-collision-points` holds
(Example 8.5 of {cite}`LupiniBoundaryMeasures2026`).

The function that is $1$ on $K_1$ and $-1$ at $x_1$ is in $H$, so $H$ separates the points of
$K$. The space $K$ has uncountably many isolated points, so it is not metrizable. The
restriction of functions to $K_1$ is an isometric linear map of $H$ onto $H_1$. We identify the
dual balls by means of it. Then $\varphi(x_1)=-\varphi(x_0)$, and on $K_1$ the map $\varphi$ is
the one for $H_1$. By {prf:ref}`prop-porcupine-simplicial`(5) the map $\theta$ is
injective on $S_{\mathbb{F}}\times K_1$. So
$\theta(S_{\mathbb{F}}\times K)=\theta(S_{\mathbb{F}}\times K_1)$ is homeomorphic to
$S_{\mathbb{F}}\times K_1$, and the set $Q$ of {prf:ref}`cor-collision-points` corresponds
to $S_{\mathbb{F}}\times\{x_0\}$. The point $x_0$ is not in the Choquet boundary, so $Q$ is
disjoint from $\operatorname{ext}X$. Since $\{x_0\}$ is a closed $G_\delta$ set in $K_1$, $Q$ is
a closed $G_\delta$ set in $\theta(S_{\mathbb{F}}\times K)$, and therefore a Baire set.

It remains to show that $H$ is simplicial and that $A_c(H)=H$. Let $\mu$ be an $H$-boundary
measure. As $\varphi(x_1)$ is not an extreme point, there is $c\in C(X)$ with
$\hat c(\varphi(x_1))>c(\varphi(x_1))$ by {prf:ref}`lem-envelopes`(4), so $|\mu|(\{x_1\})=0$ by
{prf:ref}`thm-mokobodzki`. So $\mu$ is an $H_1$-boundary measure on $K_1$. As $H_1$ is
simplicial, every set $M_{\varphi(t)}(H)$ with $t\in K_1$ contains at most one such measure, and
it contains one by {prf:ref}`thm-boundary-representation`. The same holds for $t=x_1$, since
$M_{\varphi(x_1)}(H)=\{-\mu:\mu\in M_{\varphi(x_0)}(H)\}$. If $f\in A_c(H)$, then
$f|_{K_1}\in A_c(H_1)=H_1$, and $f(x_1)=-f(x_0)$ because $-\delta_{x_0}$ is in
$M_{\varphi(x_1)}(H)$. So $A_c(H)=H$.
:::

(sec-signed-not-borel)=
## Spaces with a Borel total dilation and a signed one that is not

:::{prf:lemma}
:label: lem-sum-simplicial

Let $I$ be an infinite set, and for $i\in I$ let $K_i$ be a nonempty compact Hausdorff space and
$H_i$ a simplicial subspace of $C(K_i,\mathbb{F})$. Suppose that $A_c(H_i)=H_i$ and that $H_i$
contains a function $k_i$ with $|k_i|=1$. Let $K$ be the one-point compactification of the
disjoint union of the spaces $K_i$, with the additional point $\infty$, and let

$$
H=\{h\in C(K,\mathbb{F}):h(\infty)=0,\ h|_{K_i}\in H_i\text{ for all }i\in I\}.
$$

Then $H$ is a closed simplicial subspace of $C(K,\mathbb{F})$ with $A_c(H)=H$. If $t\in K_i$,
then $\omega_t$ is the measure that belongs to $t$ and $H_i$, regarded as a measure on $K$, and
$\omega_\infty=0$. Compare Section 13 of {cite}`LupiniBoundaryMeasures2026`.
:::

:::{prf:proof}
A function in $H_i$ becomes an element of $H$ if it is extended by $0$. In particular we regard
$k_i$ as an element of $H$. So $H$ separates the points of $K$. It is closed, since the spaces
$H_i=A_c(H_i)$ are closed.

Let $X_i$ and $\varphi_i$ be the dual ball and the evaluation map of $H_i$. Let
$R\colon X_i\to X$ be the map $\psi\mapsto(h\mapsto\psi(h|_{K_i}))$ and $E\colon X\to X_i$ the
restriction of functionals to $H_i\subseteq H$. These maps are affine and continuous, $E\circ R$
is the identity, and $R(\varphi_i(t))=\varphi(t)$ for $t\in K_i$. If $y\in X$ and $|y(k_i)|=1$,
then $y$ is in $R(X_i)$. Indeed, let $h\in H$ vanish on $K_i$ and let $\|h\|\leq1$. Then
$\|k_i+\beta h\|\leq1$ for $\beta\in\mathbb{F}$ with $|\beta|\leq1$, so
$|y(k_i)+\beta y(h)|\leq1$ for all these $\beta$, and $y(h)=0$. Hence $y=R(E(y))$.

Let $t\in K_i$ and $\mu\in M_{\varphi(t)}(H)$. Since $|k_i(t)|=1$, we have $\|\varphi(t)\|=1$
and $1=|\mu(k_i)|\leq|\mu|(K_i)\leq\|\mu\|=1$. So $\mu$ is carried by $K_i$, and
$M_{\varphi(t)}(H)$ is the set of the measures in $M_{\varphi_i(t)}(H_i)$, regarded as measures
on $K$. We show that a measure $\mu$ on $K_i$ is an $H_i$-boundary measure if and only if it is
an $H$-boundary measure. Let $\sigma=(\varphi_i)_*|\mu|\in M^+(X_i)$. Then
$\varphi_*|\mu|=R_*\sigma$. Suppose that $R_*\sigma$ is maximal and $\sigma\prec\sigma'$ on
$X_i$. If $c$ is a continuous convex function on $X$, then so is $c\circ R$ on $X_i$. So
$R_*\sigma\prec R_*\sigma'$, hence $R_*\sigma=R_*\sigma'$, and $\sigma=\sigma'$ because
$E\circ R$ is the identity. Conversely suppose that $\sigma$ is maximal and $R_*\sigma\prec\nu$
on $X$. The function $y\mapsto|y(k_i)|$ on $X$ is continuous, convex and at most $1$, and it is
$1$ on $R(\varphi_i(K_i))$. So its integral with respect to $\nu$ is at least
$\sigma(X_i)=\nu(X)$, and $\nu$ is carried by the set where it is $1$, which is contained in the
compact set $R(X_i)$. Hence $\nu=R_*\nu'$ for $\nu'=E_*\nu$. If $c$ is a continuous convex
function on $X_i$, then $c\circ E$ is one on $X$, so $\sigma\prec\nu'$. Hence $\sigma=\nu'$ and
$\nu=R_*\sigma$.

So for $t\in K_i$ the set $M_{\varphi(t)}(H)$ contains exactly one $H$-boundary measure, the one
in the statement. As $\varphi(\infty)=0$, the only element of $M_{\varphi(\infty)}(H)$ is $0$.
Hence $H$ is simplicial. If $f\in A_c(H)$, then $f(\infty)=0$ and $f|_{K_i}\in A_c(H_i)=H_i$ for
all $i$. So $f\in H$.
:::

:::{prf:theorem} Lupini
:label: thm-total-not-signed

For $\mathbb{F}=\mathbb{R}$ and for $\mathbb{F}=\mathbb{C}$ there are a compact Hausdorff space
$K$ and a closed simplicial subspace $H$ of $C(K,\mathbb{F})$ with $A_c(H)=H$ that contains no
constant function except $0$ such that $\tilde Df$ is a Borel function for every bounded Baire
function $f$ on $K$, but $D1$ is not a Borel function. For every bounded Baire function $f$ the
function $Df$ is $H$-affine, and in particular it is universally measurable
(Theorem 1.7 of {cite}`LupiniBoundaryMeasures2026`).
:::

:::{prf:proof}
For $1\leq\xi<\omega_1$ let $A_\xi\subseteq[0,1]$ be a Borel set that is not in
$\boldsymbol{\Delta}^0_\xi([0,1])$, which exists by {prf:ref}`thm-hierarchy-proper`. Let
$g_\xi$ be $1$ on $A_\xi$ and $-1$ on its complement. Let $K_\xi$ and $H_\xi$ be the porcupine
and the function space for $L=[0,1]$, $\Gamma=\{1,-1\}$ and $g_\xi$. The function
$(t,s,j)\mapsto s$ is in $H_\xi$, and $H_\xi$ is simplicial with $A_c(H_\xi)=H_\xi$ by
{prf:ref}`prop-porcupine-simplicial`. Let $K$ and $H$ be as in
{prf:ref}`lem-sum-simplicial`. Since all functions in $H$ vanish at $\infty$, $H$ contains no
constant except $0$. On $K_\xi$ the dilations of a function $f$ on $K$ are those of
$f|_{K_\xi}$.

Let $f\in C(K,\mathbb{F})$. For $n\geq1$ the compact set $\{|f-f(\infty)|\geq1/n\}$ is contained
in the union of finitely many of the open sets $K_\xi$. So $f$ is equal to the constant
$f(\infty)$ on $K_\xi$ for all but countably many $\xi$, and for these $\xi$ the function
$\tilde Df$ is also equal to $f(\infty)$ on $K_\xi$. On each of the remaining sets $K_\xi$ the
function $\tilde Df$ is a Borel function by {prf:ref}`thm-porcupine-dilations`(1), and
$\tilde Df(\infty)=0$. So the preimage of a Borel set under $\tilde Df$ is the union of
countably many Borel sets, possibly the open set $\bigcup K_\xi$, where $\xi$ runs through the
other indices, and possibly $\{\infty\}$. Hence $\tilde Df$ is a Borel function. By
{prf:ref}`lem-bounded-baire` this holds for all bounded Baire functions $f$, and the last
statement follows from {prf:ref}`thm-dilation-measurability`.

For a subset $E$ of $K$ we call $\{t\in[0,1]:(t,1,0)\in E\cap K_\xi\}$ the trace of $E$ on
$K_\xi$. By {prf:ref}`prop-porcupine-simplicial`(2), $D1$ takes the value $g_\xi(t)$ at
the point $(t,1,0)$ of $K_\xi$. Suppose that $D1$ is a Borel function. Then $\{D1=1\}$ is a
Borel set, and its trace on $K_\xi$ is $A_\xi$ for every $\xi$. Let $\mathcal{S}$ be the set of
the subsets $E$ of $K$ for which there is $\alpha<\omega_1$ such that for all $\xi$ the trace of
$E$ on $K_\xi$ is in $\boldsymbol{\Delta}^0_\alpha([0,1])$. The map $t\mapsto(t,1,0)$ is
continuous by {prf:ref}`prop-graph-porcupine`(1), so the traces of open sets are open,
and $\mathcal{S}$ contains the open sets, with $\alpha=2$. It also contains the complements of
its elements. Let $E_1,E_2,\dots$ be in $\mathcal{S}$. There is $\alpha<\omega_1$ such that all
traces of all these sets are in $\boldsymbol{\Delta}^0_\alpha([0,1])$. The traces of their union
are in $\boldsymbol{\Sigma}^0_\alpha([0,1])\subseteq\boldsymbol{\Delta}^0_{\alpha+1}([0,1])$ by
{prf:ref}`prop-hierarchy-inclusions` and {prf:ref}`prop-hierarchy-closure`, so the union is
in $\mathcal{S}$. So $\mathcal{S}$ contains all Borel sets. But the traces $A_\xi$ are not all
in $\boldsymbol{\Delta}^0_\alpha([0,1])$ for any $\alpha<\omega_1$, a contradiction.
:::

By {prf:ref}`thm-signed-to-total`(2) the function $r$ is not a Baire function on the space of
{prf:ref}`thm-total-not-signed`. Indeed, $\{r>0\}$ is the union of uncountably many disjoint
nonempty open sets, so it is not Lindelöf.

There are related dilations for functions on dual balls. Let $E$ be a Banach space whose dual
space is isometrically isomorphic to $L_1(m)$ for a measure $m$, and let $X$ be the dual ball of
$E$. For $c\in C(X,\mathbb{F})$ let

$$
Sc(y)=\int_{S_{\mathbb{F}}}\bar\alpha\,c(\alpha y)\,d\sigma(\alpha)\qquad(y\in X),
$$

where $\sigma$ is the rotation invariant probability measure on $S_{\mathbb{F}}$. This is the
odd part of $c$ for real scalars, and the homogeneous part for complex ones. All maximal
probability measures $\nu$ on $X$ with a given barycentre $y$ have the same integral $\nu(Sc)$
for every $c$ (Fact 1.1 and the proof of Fact 1.3 of {cite}`Spurny2026`). This integral, as a
function of $y$, was studied by Spurný and by Ondřej and Spurný. It is always a
Borel function; see Fact 1.3(a) and, for separable $E$, Theorem 2.1 of {cite}`Spurny2026` and
Lemma 2.9(a) of {cite}`OndrejSpurny2026`. The function $f$ in
{prf:ref}`cor-nonmeasurable-dilations` is not of the form $(Sc)\circ\varphi$, since it
takes the values $1$ and $0$ at two points with opposite evaluations. Kalenda and Spurný
consider dilations for spaces of functions with values in a Banach space, under the assumption
that an associated space of scalar functions contains the constants
(Section 8 of {cite}`KalendaSpurny2026`). For a Banach space $Y$, the positive measures on
$K\times B_{Y^*}$ that represent functionals on the space of the continuous functions $K\to Y$
are studied in {cite}`KalendaSpurny2025Transference`.
