(sec-koopman-representations)=
# Koopman representations

The Koopman representation of a measure-preserving action of a group lets the group act by unitary operators on the square integrable
functions: a group element moves a function by moving its argument. For example, the real line acts on the circle $\mathbb{R}/\mathbb{Z}$ by
the rotations $u\mapsto u+t$, and the function $e^{2\pi inu}$ is multiplied by the number $e^{2\pi int}$ when $u$ is replaced by $u+t$. So
the Fourier series of a function splits the representation into representations of dimension one. Many properties of an action can be read
off this linear picture. For a finite measure the action is ergodic if and only if the constant functions are the only fixed vectors.

This page contains, as its main results, the theorem that the Koopman representation of a measurable action is strongly continuous if the
group is a Baire space, for example a locally compact group or a Polish group, and the invariant measure is s-finite
({prf:ref}`thm-koopman-representations-of-measurable-actions`), so that every measurable flow that preserves such a measure defines a
one-parameter group of unitary operators ({prf:ref}`cor-koopman-group-of-a-flow`); the characterisations of ergodicity by fixed vectors, for
finite measures ({prf:ref}`thm-ergodicity-and-fixed-vectors`), and by convex hulls of orbits, for probability measures
({prf:ref}`cor-ergodicity-and-convex-hulls`), the second of which follows from a mean ergodic theorem for semigroups of contractions of a
Hilbert space ({prf:ref}`thm-mean-ergodic-theorem-for-semigroups`); the convergence of the averaged correlations of an ergodic measurable
flow on a probability space ({prf:ref}`thm-averaged-correlations-of-ergodic-flows`); and the theorem that the map of such a flow at the time
$t\neq0$ is ergodic if and only if no eigenvalue $\lambda\neq0$ of the flow satisfies $\lambda t\in2\pi\mathbb{Z}$
({prf:ref}`thm-time-maps-of-ergodic-flows`).

It also contains the definition of the Koopman representation ({prf:ref}`def-koopman-representation`) and its rules
({prf:ref}`prop-rules-for-the-koopman-representation`); measurable flows ({prf:ref}`def-measurable-flow`), for example all continuous flows
({prf:ref}`prop-continuous-flows-are-measurable`); the joint continuity of the Koopman operators of a continuous action that preserves a
locally finite and inner regular measure on a Hausdorff space ({prf:ref}`thm-koopman-operators-of-continuous-actions`); the eigenfunctions
of an action ({prf:ref}`def-eigenfunction-of-an-action`), which can be chosen bounded ({prf:ref}`prop-bounded-eigenfunctions`), those of an
ergodic action ({prf:ref}`thm-eigenfunctions-of-ergodic-actions`), and the eigenvalues of a measurable flow
({prf:ref}`prop-eigenvalues-of-a-measurable-flow`); and examples ({prf:ref}`ex-koopman-representations`).

**Conventions.** Actions of semigroups, the preimages $s^{-1}(A)=\{x\in X:sx\in A\}$, invariant measures, almost invariant sets, and ergodic
actions are as on [](#sec-ergodic-group-actions), and the Koopman operator of a single map is as on
[](#sec-koopman-operator-mean-ergodic-theorem). The spaces $L^p(\mu)$ consist of real or of complex functions, and $1_A$ is the indicator
function of a set $A$. Inner products are linear in the first variable, so that $\langle f,g\rangle=\int f\,\overline g\,d\mu$ in
$L^2(\mu)$. For eigenfunctions and unitary representations the functions are complex. Topological groups are Hausdorff spaces. A topological
space is regarded as a measurable space with its Borel sets, and products of measurable spaces have the product $\sigma$-algebra. As usual
$\mathbb{N}=\{0,1,2,\dots\}$, and $\pi\colon\mathbb{R}\to\mathbb{T}$ is the projection onto $\mathbb{T}=\mathbb{R}/\mathbb{Z}$; the letter
$\pi$ also denotes the Koopman representation, with an element of the group as its argument.

(sec-kr-definition)=
## Definition and rules

:::{prf:definition} Koopman representation
:label: def-koopman-representation

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$. For $s\in S$ let $U_s$ be the Koopman
operator of the map $x\mapsto sx$, so that

$$
(U_sf)(x)=f(sx)
$$

for every $f\in L^p(\mu)$ with $0<p\leq\infty$ and almost every $x\in X$. If $S=G$ is a group, then the map that assigns to $g\in G$ the
operator $\pi(g)=U_{g^{-1}}$, that is,

$$
(\pi(g)f)(x)=f(g^{-1}x),
$$

on the complex Hilbert space $L^2(\mu)$ is the *Koopman representation* of the action. The operators $\pi(g)$ are also considered on the
other spaces $L^p(\mu)$.
:::

:::{prf:proposition} Rules for the Koopman representation
:label: prop-rules-for-the-koopman-representation

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$, and let $0<p\leq\infty$.

1. For $s,t\in S$ we have $U_sU_t=U_{ts}$ and $\|U_sf\|_p=\|f\|_p$ for every $f\in L^p(\mu)$. If $S=G$ is a group with the identity element
   $e$, then $\pi(gh)=\pi(g)\pi(h)$ and $\pi(e)=I$ for all $g,h\in G$, and on $L^2(\mu)$ the operator $\pi(g)$ is unitary with
   $\pi(g)^*=\pi(g^{-1})=U_g$.
1. Let $s\in S$ and $A,B\in\mathcal{A}$ with $\mu(A)<\infty$ and $\mu(B)<\infty$. Then $U_s1_A=1_{s^{-1}(A)}$ and
   $\langle U_s1_A,1_B\rangle=\mu(s^{-1}(A)\cap B)$, and $\|U_s1_A-1_A\|_p^p=\mu(s^{-1}(A)\mathbin{\triangle}A)$ if $p<\infty$.
1. Let $\mu$ be finite. Then $U_sc=c$ for every constant function $c$, and $\int U_sf\,d\mu=\int f\,d\mu$ for every $f\in L^1(\mu)$. So the
   functions $f\in L^2(\mu)$ with $\int f\,d\mu=0$, which form the orthogonal complement of the constant functions, are mapped to functions
   of this kind by all operators $U_s$.
:::

:::{prf:proof}
(1) The map $x\mapsto tsx=t(sx)$ is the composite of $x\mapsto sx$ and $x\mapsto tx$, and so $U_{ts}=U_sU_t$ by
{prf:ref}`prop-rules-for-the-koopman-operator`(2). The second equation is {prf:ref}`prop-invariant-measures-and-integrals`(2). In a group
$\pi(gh)=U_{h^{-1}g^{-1}}=U_{g^{-1}}U_{h^{-1}}=\pi(g)\pi(h)$, and $\pi(e)$ is the Koopman operator of the identity map. So $\pi(g)$ is a
bijective linear isometry of $L^2(\mu)$ with the inverse $\pi(g^{-1})$, that is, a unitary operator with this adjoint.

(2) The function $x\mapsto1_A(sx)$ is the indicator function of $s^{-1}(A)$. The product of the indicator functions of two sets is the
indicator function of their intersection, and $|1_{s^{-1}(A)}-1_A|$ is the indicator function of $s^{-1}(A)\mathbin{\triangle}A$.

(3) The first claim is clear, and the second is contained in {prf:ref}`prop-invariant-measures-and-integrals`(2). A function $f\in L^2(\mu)$
is orthogonal to the constant functions if and only if $\int f\,d\mu=\langle f,1\rangle=0$.
:::

If $G$ is a topological group, then its Koopman representation is a unitary representation in the sense of
{prf:ref}`def-unitary-representation` only if it is also strongly continuous. This is not always the case
({prf:ref}`ex-koopman-representations`). The next section gives conditions for it.

For the action of the additive monoid $\mathbb{N}$ by the iterates of a map $T$ that preserves $\mu$, the operator $U_n$ is the power
$U_T^n$ of the Koopman operator of $T$. The order of the factors in $U_sU_t=U_{ts}$ is reversed because a map acts on functions from the
right. This is why the inverse stands in the definition of $\pi$. For commutative semigroups, such as $\mathbb{N}$ and $\mathbb{R}$, the
order does not matter, and the operators $U_t$ themselves are used.

(sec-kr-continuity)=
## Continuity

A unitary representation of a topological group is required to be strongly continuous. The Koopman representation has this property if the
group acts continuously on a Hausdorff space and the measure is locally finite and inner regular. It also has it if the action is only
measurable in both variables, for every group that is a Baire space and every s-finite measure. The first case follows from the continuity
of the preimages of a set in measure.

:::{prf:theorem} Koopman operators of continuous actions
:label: thm-koopman-operators-of-continuous-actions

Let $X$ be a Hausdorff space, and let $\mu$ be a locally finite and inner regular Borel measure on $X$. Let $P$ be a topological space, and
let $P\times X\to X$, $(a,x)\mapsto ax$, be a continuous map such that $x\mapsto ax$ preserves $\mu$ for every $a\in P$. Let
$1\leq p<\infty$, and let $(U_af)(x)=f(ax)$ for $f\in L^p(\mu)$. Then the map

$$
P\times L^p(\mu)\to L^p(\mu),\qquad(a,f)\mapsto U_af,
$$

is continuous.
:::

:::{prf:proof}
Let $q\in P$, $f\in L^p(\mu)$, and $\varepsilon>0$. By {prf:ref}`thm-density-simple-functions`(1) there is a linear combination
$h=\sum_{i=1}^nc_i1_{A_i}$ with $\mu(A_i)<\infty$ and $\|f-h\|_p<\varepsilon$. For $a\in P$ we have
$\|U_ah-U_qh\|_p\leq\sum_i|c_i|\,\mu(a^{-1}(A_i)\mathbin{\triangle}q^{-1}(A_i))^{1/p}$, and by
{prf:ref}`lem-continuity-of-preimages-in-measure` there is a neighbourhood $V$ of $q$ such that this number is less than $\varepsilon$ for
every $a\in V$. The operators $U_a$ are isometric ({prf:ref}`prop-invariant-measures-and-integrals`(2)). So for $a\in V$ and
$f'\in L^p(\mu)$ with $\|f'-f\|_p<\varepsilon$ the distance $\|U_af'-U_qf\|_p$ is at most

$$
\|f'-f\|_p+\|f-h\|_p+\|U_ah-U_qh\|_p+\|h-f\|_p<4\varepsilon .
$$
:::

If a topological group $G$ acts continuously on $X$ and preserves $\mu$, then the theorem for $P=G$ and the continuous map
$(g,x)\mapsto g^{-1}x$ shows that its Koopman representation is a unitary representation of $G$ in the sense of
{prf:ref}`def-unitary-representation`. For $p=\infty$ the theorem fails: if $\lambda$ is the Haar measure on $\mathbb{T}$ and
$A\subseteq\mathbb{T}$ is an arc with $0<\lambda(A)<\lambda(\mathbb{T})$, then the indicator functions of $A$ and of $A+u$ have the distance
$1$ in $L^\infty(\lambda)$ for every small $u\neq0$.

An action is often only known to be measurable. If the measure is s-finite, this is enough for every group that is a Baire space. The reason
is that all translates of a function lie in a separable space of functions, so that a category argument applies.

:::{prf:theorem} Koopman representations of measurable actions
:label: thm-koopman-representations-of-measurable-actions

Let $G$ be a topological group that is a Baire space, for example a locally compact group or a Polish group. Let $G$ act on a measurable
space $(X,\mathcal{A})$ such that the map $G\times X\to X$, $(g,x)\mapsto gx$, is measurable, and let $\mu$ be an s-finite measure on
$\mathcal{A}$ that is invariant under $G$.

1. For $1\leq p<\infty$ and $f\in L^p(\mu)$ the map $g\mapsto\pi(g)f$ from $G$ to $L^p(\mu)$ is continuous. In particular the Koopman
   representation of $G$ on $L^2(\mu)$ is a unitary representation.
1. If $A\in\mathcal{A}$ and $\mu(A)<\infty$, then $\mu(g^{-1}(A)\mathbin{\triangle}A)\to0$ as $g$ tends to the identity element.
:::

:::{prf:proof}
Locally compact groups and Polish groups are Baire spaces by {prf:ref}`thm-baire-locally-compact` and {prf:ref}`thm-baire-category`.

(1) We choose for $f$ a measurable function on $X$ with values in $\mathbb{C}$. The function $F(g,x)=f(g^{-1}x)$ on $G\times X$ is
measurable, because the action is measurable in both variables and the map $g\mapsto g^{-1}$ is continuous.

*The functions $\pi(g)f$ lie in a separable space.* Let $D_1,D_2,\dots$ be a countable base of $\mathbb{C}$. The product $\sigma$-algebra on
$G\times X$ is generated by the sets $B\times A$ with a Borel set $B\subseteq G$ and $A\in\mathcal{A}$
({prf:ref}`prop-maps-into-products`(2)). By {prf:ref}`lem-countably-many-generators` the set $F^{-1}(D_k)$ belongs, for every $k$, to the
$\sigma$-algebra generated by countably many sets of this kind. Let $\mathcal{A}_0\subseteq\mathcal{A}$ be the $\sigma$-algebra on $X$ that
is generated by all the countably many sets $A$ that occur here for $k=1,2,\dots$. Then $F$ is measurable for the product of the Borel sets
of $G$ with $\mathcal{A}_0$. So for every $g\in G$ the function $F(g,\cdot)$, which represents $\pi(g)f$, is measurable for $\mathcal{A}_0$
({prf:ref}`prop-maps-into-products`(3)).

Let $\mu_0$ be the measure $\mu$ on the $\sigma$-algebra $\mathcal{A}_0$. It is the image of $\mu$ under the identity map from
$(X,\mathcal{A})$ to $(X,\mathcal{A}_0)$. So it is s-finite ({prf:ref}`prop-s-finite-measures`(2)), and the integrals of functions that are
measurable for $\mathcal{A}_0$ are the same for $\mu_0$ and for $\mu$ ({prf:ref}`prop-integrals-for-derived-measures`(1)). In this sense
$L^p(\mu_0)$ is a subspace of $L^p(\mu)$, and it contains $\pi(g)f$ for every $g\in G$.

This subspace is separable. Indeed, by {prf:ref}`cor-sigma-finite-part` there is a set $Y\in\mathcal{A}_0$ such that the restriction
$\mu_0|_Y$ is $\sigma$-finite and every set in $\mathcal{A}_0$ that is disjoint from $Y$ has the measure $0$ or $\infty$. For
$h\in L^p(\mu_0)$ and $n\geq1$ the set of the $x\in X\setminus Y$ with $|h(x)|^p\geq\frac1n$ has finite measure by Markov's inequality
({prf:ref}`prop-markov-inequality`(1)), and so it has measure $0$. Hence $h=0$ almost everywhere outside $Y$, and $L^p(\mu_0)$ is the same
space as $L^p(\mu_0|_Y)$. The latter is separable by {prf:ref}`prop-separability-lebesgue-spaces`(1), because $\mathcal{A}_0$ is generated
by countably many sets.

*The category argument.* Let $\varepsilon>0$, and let $h_1,h_2,\dots$ be functions that are measurable for $\mathcal{A}_0$ and represent a
dense sequence in $L^p(\mu_0)$. The function $(g,x)\mapsto|f(g^{-1}x)-h_n(x)|^p$ on $G\times X$ is measurable, and by
{prf:ref}`lem-measures-of-sections` its integral $\|\pi(g)f-h_n\|_p^p$ over $x$ is a measurable function of $g$. So the sets
$B_n=\{g\in G:\|\pi(g)f-h_n\|_p<\varepsilon\}$ are Borel sets, and their union is $G$. The group $G$ is not meagre in itself
({prf:ref}`prop-baire-groups`), and so one of these sets, $B$, is not meagre ({prf:ref}`prop-meagre`(1)). It has the Baire property
({prf:ref}`prop-baire-property`(1)). By Pettis's theorem ({prf:ref}`thm-pettis`) the set $\{a^{-1}b:a,b\in B\}$ contains a neighbourhood $V$
of the identity element. For $a,b\in B$ we have

$$
\|\pi(a^{-1}b)f-f\|_p=\|\pi(b)f-\pi(a)f\|_p<2\varepsilon ,
$$

because $\pi(a)$ is isometric. So $\|\pi(h)f-f\|_p<2\varepsilon$ for every $h\in V$, and
$\|\pi(gh)f-\pi(g)f\|_p=\|\pi(h)f-f\|_p<2\varepsilon$ for all $g\in G$ and $h\in V$.

(2) By {prf:ref}`prop-rules-for-the-koopman-representation`(2), $\mu(g^{-1}(A)\mathbin{\triangle}A)=\|\pi(g^{-1})1_A-1_A\|_2^2$, and this
tends to $0$ by (1).
:::

None of the three conditions, that $\mu$ is s-finite, that the action is measurable in both variables, and that $G$ is a Baire space, can be
left out, as the first three parts of {prf:ref}`ex-koopman-representations` show.

The most important case is $G=\mathbb{R}$.

:::{prf:definition} Measurable flow
:label: def-measurable-flow

A *measurable flow* on a measurable space $X$ is an action $(t,x)\mapsto\varphi_t(x)$ of the additive group $\mathbb{R}$ on $X$ for which
the map $\mathbb{R}\times X\to X$ is measurable. So $\varphi_0(x)=x$ and $\varphi_{s+t}(x)=\varphi_s(\varphi_t(x))$ for all
$s,t\in\mathbb{R}$ and $x\in X$. The map $\varphi_t\colon X\to X$ is the *time map* of the flow $\varphi$ for the time $t$. The flow
*preserves* a measure $\mu$ on $X$, and it is *ergodic* for $\mu$, if this holds for the action of $\mathbb{R}$. If $\varphi$ preserves
$\mu$, we write $U_tf=f\circ\varphi_t$.
:::

:::{prf:proposition} Continuous flows are measurable
:label: prop-continuous-flows-are-measurable

Every flow of $\mathbb{R}$ on a topological space $X$ in the sense of {prf:ref}`def-topological-flow` is a measurable flow on $X$ with the
$\sigma$-algebra of its Borel sets.
:::

:::{prf:proof}
Let $V\subseteq X$ be open, and let $W=\{(t,x):\varphi_t(x)\in V\}$, which is an open subset of $\mathbb{R}\times X$. For a bounded open
interval $I$ with rational end points let $V_I$ be the union of all open sets $V'\subseteq X$ with $I\times V'\subseteq W$. Every point of
$W$ has a neighbourhood of the form $I\times V'\subseteq W$, and so $W$ is the union of the countably many sets $I\times V_I$. Hence $W$
belongs to the product of the two Borel $\sigma$-algebras. The open sets generate the Borel sets of $X$, and so the map
$(t,x)\mapsto\varphi_t(x)$ is measurable.
:::

:::{prf:corollary} The Koopman group of a flow
:label: cor-koopman-group-of-a-flow

Let $\varphi$ be a measurable flow on a measurable space $(X,\mathcal{A})$ that preserves an s-finite measure $\mu$.

1. For $1\leq p<\infty$ the operators $U_tf=f\circ\varphi_t$ with $t\in\mathbb{R}$ form a strongly continuous group of isometries of
   $L^p(\mu)$, and on the complex Hilbert space $L^2(\mu)$ they form a strongly continuous unitary group.
1. Let $A,B\in\mathcal{A}$ with $\mu(A)<\infty$ and $\mu(B)<\infty$. Then $\mu(\varphi_t^{-1}(A)\mathbin{\triangle}A)\to0$ as $t\to0$, and
   the function $t\mapsto\mu(\varphi_t^{-1}(A)\cap B)$ is continuous on $\mathbb{R}$.
:::

:::{prf:proof}
The group $\mathbb{R}$ is locally compact. So (1) and the first claim in (2) follow from
{prf:ref}`thm-koopman-representations-of-measurable-actions` and {prf:ref}`prop-rules-for-the-koopman-representation`(1), since
$U_t=\pi(-t)$. The second claim in (2) follows from (1), because $\mu(\varphi_t^{-1}(A)\cap B)=\langle U_t1_A,1_B\rangle$.
:::

By Stone's theorem ({prf:ref}`thm-stone`) the group on the complex Hilbert space $L^2(\mu)$ has the form $U_t=e^{itA}$ with a self-adjoint
operator $A$, which is unbounded in general. For the translations of the real line, $A$ is the operator $f\mapsto-if'$
({prf:ref}`ex-translation-group`).

(sec-kr-ergodicity)=
## Ergodicity and averages

:::{prf:theorem} Ergodicity and fixed vectors
:label: thm-ergodicity-and-fixed-vectors

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$, let $\mu$ be finite, and let
$0<p\leq\infty$. The action is ergodic if and only if the constant functions are the only functions $f\in L^p(\mu)$ with $U_sf=f$ for every
$s\in S$.
:::

:::{prf:proof}
If the action is ergodic, then every such function is constant almost everywhere by {prf:ref}`thm-invariant-functions-of-ergodic-actions`.
Conversely let the constant functions be the only ones, and let $A\in\mathcal{A}$ be almost invariant. Then $U_s1_A=1_{s^{-1}(A)}=1_A$ for
every $s\in S$, and $1_A\in L^p(\mu)$ because $\mu$ is finite. So $1_A$ is constant almost everywhere, and $\mu(A)=0$ or
$\mu(X\setminus A)=0$. By {prf:ref}`prop-criteria-for-ergodic-actions`(3) the action is ergodic.
:::

For an infinite measure and $p<\infty$ the condition on the fixed vectors does not imply ergodicity. Let $\mathbb{R}$ act on $\mathbb{R}^2$
by $\varphi_t(x,y)=(x+t,y)$, with Lebesgue measure. The set of the points with $y>0$ is invariant, so the action is not ergodic. But $0$ is
the only fixed vector in $L^2(\mathbb{R}^2)$, because the square of the modulus of a fixed vector has the same integral over all strips
$[n,n+1)\times\mathbb{R}$ with $n\in\mathbb{Z}$.

For the powers of one contraction ({prf:ref}`thm-mean-ergodic-hilbert`) and for a one-parameter semigroup
({prf:ref}`thm-mean-ergodic-semigroup`) the mean ergodic theorem gives the projection onto the fixed vectors as a limit of averages along
the orbit. An arbitrary semigroup may have no averages of this kind, but the projection can still be found in the closed convex hull of the
orbit.

:::{prf:theorem} Mean ergodic theorem for semigroups of contractions
:label: thm-mean-ergodic-theorem-for-semigroups

Let $\mathcal{S}$ be a nonempty set of linear operators on a Hilbert space $H$ with $\|V\|\leq1$ and $VW\in\mathcal{S}$ for all
$V,W\in\mathcal{S}$. Let $F$ be the closed subspace of the vectors $h\in H$ with $Vh=h$ for every $V\in\mathcal{S}$, and let $P$ be the
orthogonal projection onto $F$. For $f\in H$ let $C(f)$ be the closed convex hull of $\{Vf:V\in\mathcal{S}\}$. Then $Pf$ is the only element
of $C(f)\cap F$, and it is the element of $C(f)$ with the smallest norm.
:::

:::{prf:proof}
If $V\in\mathcal{S}$ and $h\in F$, then $V^*h=h$, because $\|V^*h\|\leq\|h\|$ ({prf:ref}`prop-hilbert-adjoint`(2)) and

$$
\|V^*h-h\|^2=\|V^*h\|^2-2\operatorname{Re}\langle V^*h,h\rangle+\|h\|^2=\|V^*h\|^2-2\operatorname{Re}\langle h,Vh\rangle+\|h\|^2\leq0 .
$$

So $\langle Vf,h\rangle=\langle f,h\rangle$ for all $V\in\mathcal{S}$ and $h\in F$. The set of the $c\in H$ with
$\langle c,h\rangle=\langle f,h\rangle$ for all $h\in F$ is convex and closed, and so it contains $C(f)$. By
{prf:ref}`thm-closed-convex-projection`(4) this means that $Pc=Pf$ for every $c\in C(f)$. In particular an element $c$ of $C(f)\cap F$
satisfies $c=Pc=Pf$.

The set $C(f)$ is not empty, and by {prf:ref}`thm-closed-convex-projection`(1) it has a unique element $c$ of the smallest norm. Let
$V\in\mathcal{S}$. The set of the $w\in H$ with $Vw\in C(f)$ is convex and closed, and it contains $Wf$ for every $W\in\mathcal{S}$, since
$VW\in\mathcal{S}$. So it contains $C(f)$, and hence $Vc\in C(f)$. Since $\|Vc\|\leq\|c\|$, it follows that $Vc=c$. Therefore
$c\in C(f)\cap F$, and $c=Pf$.
:::

:::{prf:corollary} Ergodicity and convex hulls
:label: cor-ergodicity-and-convex-hulls

Let a nonempty semigroup $S$ act on a probability space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$. The action is ergodic if
and only if, for every $f\in L^2(\mu)$, the constant function $\int f\,d\mu$ belongs to the closed convex hull of $\{U_sf:s\in S\}$ in
$L^2(\mu)$.
:::

:::{prf:proof}
The operators $U_s$ satisfy the assumptions of {prf:ref}`thm-mean-ergodic-theorem-for-semigroups` by
{prf:ref}`prop-rules-for-the-koopman-representation`(1). If the action is ergodic, then the subspace $F$ consists of the constant functions
({prf:ref}`thm-ergodicity-and-fixed-vectors`), and $Pf=\langle f,1\rangle1=\int f\,d\mu$. This is an element of the closed convex hull.
Conversely let the condition hold, and let $U_sf=f$ for every $s\in S$. Then the closed convex hull is $\{f\}$, and so $f=\int f\,d\mu$ is
constant. By {prf:ref}`thm-ergodicity-and-fixed-vectors` the action is ergodic.
:::

For a flow the averages over time intervals converge, and this gives the following form of independence on average.

:::{prf:theorem} Averaged correlations of an ergodic flow
:label: thm-averaged-correlations-of-ergodic-flows

Let $\varphi$ be a measurable flow on a probability space $(X,\mathcal{A},\mu)$ that is ergodic for $\mu$. For all $f,g\in L^2(\mu)$

$$
\frac1T\int_0^T\int f(\varphi_t(x))\,\overline{g(x)}\,d\mu(x)\,dt\to\int f\,d\mu\int\overline g\,d\mu\qquad\text{as }T\to\infty .
$$
:::

:::{prf:proof}
The operators $U_t$ with $t\geq0$ form a strongly continuous semigroup of isometries of $L^2(\mu)$
({prf:ref}`cor-koopman-group-of-a-flow`(1)). If $U_th=h$ for every $t\geq0$, then also $U_{-t}h=h$, and $h$ is constant by
{prf:ref}`thm-ergodicity-and-fixed-vectors`. So the projection onto the fixed vectors is $f\mapsto\langle f,1\rangle1$, and by
{prf:ref}`thm-mean-ergodic-semigroup`(1) the averages $\frac1T\int_0^TU_tf\,dt$ converge to the constant $\int f\,d\mu$ in $L^2(\mu)$. The
claim follows by taking inner products with $g$, which can be interchanged with the integral over $t$
({prf:ref}`prop-bochner-integral-properties`(1)).
:::

Conversely, a measurable flow that preserves $\mu$ and has this property is ergodic: for an almost invariant set $A\in\mathcal{A}$ and
$f=g=1_A$ the left side is $\mu(A)$ for every $T$, and so $\mu(A)=\mu(A)^2$. In the theorem positive and negative deviations of the
correlations from their limit can cancel each other. If the numbers $\mu(\varphi_t^{-1}(A)\cap B)-\mu(A)\mu(B)$ tend to $0$ as
$|t|\to\infty$ for all $A,B\in\mathcal{A}$, then the flow is mixing ({prf:ref}`def-mixing-action`(3)). If the averages of their absolute
values over $[0,T]$ tend to $0$ as $T\to\infty$, then it is weakly mixing ({prf:ref}`thm-weak-mixing-of-flows`).

(sec-kr-eigenfunctions)=
## Eigenfunctions

An eigenfunction of an action is a common eigenvector of the operators $U_s$. The following definition does not require it to be square
integrable. If the measure is finite, then this makes no difference for the eigenvalues, because every eigenvalue has a bounded
eigenfunction ({prf:ref}`prop-bounded-eigenfunctions`).

:::{prf:definition} Eigenfunctions of an action
:label: def-eigenfunction-of-an-action

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$. An *eigenfunction* of the action is a
function $f\colon X\to\mathbb{C}$ that is measurable for $\mathcal{A}_\mu$ and not equal to $0$ almost everywhere, such that there is a
function $\chi\colon S\to\mathbb{C}$ with $|\chi(s)|=1$ and

$$
f(sx)=\chi(s)f(x)\qquad\text{for every }s\in S\text{ and almost every }x\in X .
$$

The function $\chi$ is determined by $f$. It is the *eigenvalue* of $f$, and $f$ is an eigenfunction *for* $\chi$. A real number $\lambda$
is an *eigenvalue* of a measurable flow $\varphi$ that preserves $\mu$ if there is an eigenfunction $f$ with
$f\circ\varphi_t=e^{i\lambda t}f$ almost everywhere for every $t\in\mathbb{R}$, and $f$ is then an eigenfunction for $\lambda$.
:::

An element $f\neq0$ of $L^p(\mu)$ with $U_sf=\chi(s)f$ for all $s\in S$ is an eigenfunction, since $|\chi(s)|=1$ follows from
$\|U_sf\|_p=\|f\|_p$. The eigenvalue is a homomorphism: for $s,t\in S$ we have $f(stx)=\chi(s)f(tx)$ for almost every $x$, because
$x\mapsto tx$ preserves $\mu$, and so $\chi(st)f=\chi(s)\chi(t)f$ almost everywhere and $\chi(st)=\chi(s)\chi(t)$. For the action of
$\mathbb{N}$ by the iterates of a map $T$ the eigenvalues are the functions $n\mapsto c^n$, where $c$ is a number with $|c|=1$ and
$f\circ T=cf$ almost everywhere (compare {prf:ref}`def-eigenfunction-of-a-map`).

:::{prf:proposition} Bounded eigenfunctions
:label: prop-bounded-eigenfunctions

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ such that the action preserves $\mu$, and let $f$ be an eigenfunction for
$\chi$. Let $f_1(x)=f(x)/|f(x)|$ if $f(x)\neq0$, and $f_1(x)=0$ if $f(x)=0$. Then $f_1$ is an eigenfunction for $\chi$ as well. So every
eigenvalue of the action has a bounded eigenfunction, and if $\mu$ is finite, then it has an eigenfunction that belongs to $L^p(\mu)$ for
every $p$ with $0<p\leq\infty$.
:::

:::{prf:proof}
Let $s\in S$. For almost every $x$ we have $f(sx)=\chi(s)f(x)$, and then also $|f(sx)|=|f(x)|$, because $|\chi(s)|=1$. For such an $x$
either both $f(sx)$ and $f(x)$ are $0$, or we can divide the first equation by the second one. In both cases $f_1(sx)=\chi(s)f_1(x)$. The
function $f_1$ is measurable for $\mathcal{A}_\mu$, it is $0$ only where $f$ is $0$, and $|f_1|\leq1$.
:::

:::{prf:theorem} Eigenfunctions of ergodic actions
:label: thm-eigenfunctions-of-ergodic-actions

Let a semigroup $S$ act on a measure space $(X,\mathcal{A},\mu)$ such that the action is ergodic for $\mu$, and let $f$ be an eigenfunction
for $\chi$.

1. There is a number $r>0$ with $|f|=r$ almost everywhere. So if $\mu$ is finite, then $f\in L^p(\mu)$ for $0<p\leq\infty$.
1. If $g\colon X\to\mathbb{C}$ is measurable for $\mathcal{A}_\mu$ and, for every $s\in S$, $g(sx)=\chi(s)g(x)$ for almost every $x$, then
   $g=af$ almost everywhere for some $a\in\mathbb{C}$.
1. The eigenvalues of the action form a group under the multiplication of functions on $S$.
:::

:::{prf:proof}
(1) The function $|f|$ satisfies $|f(sx)|=|f(x)|$ for every $s$ and almost every $x$, and so it is constant almost everywhere by
{prf:ref}`thm-invariant-functions-of-ergodic-actions`. The constant is not $0$.

(2) By (1) the function $g/f$ is defined almost everywhere. For every $s\in S$ it has the same value at $sx$ and at $x$ for almost every
$x$. So it is constant almost everywhere by the same theorem.

(3) The constant function $1$ is an eigenfunction for the constant function $1$ on $S$, since $\mu(X)>0$ by the assumption on $f$. The
function $\overline f$ is an eigenfunction for $\overline\chi=\chi^{-1}$. If $f'$ is an eigenfunction for $\chi'$, then $|ff'|$ is almost
everywhere equal to a positive constant by (1), and so $ff'$ is an eigenfunction for $\chi\chi'$.
:::

:::{prf:proposition} Eigenvalues of a measurable flow
:label: prop-eigenvalues-of-a-measurable-flow

Let $\varphi$ be a measurable flow on a measurable space $(X,\mathcal{A})$ that preserves an s-finite measure $\mu$.

1. Let $f$ be an eigenfunction for $\chi\colon\mathbb{R}\to\mathbb{C}$. There is exactly one $\lambda\in\mathbb{R}$ with
   $\chi(t)=e^{i\lambda t}$ for every $t\in\mathbb{R}$.
1. Two eigenfunctions in $L^2(\mu)$ for different real numbers are orthogonal. If $L^2(\mu)$ is separable, then only countably many real
   numbers have an eigenfunction in $L^2(\mu)$. So if $\mu$ is finite and $L^2(\mu)$ is separable, then the flow has only countably many
   eigenvalues.
:::

:::{prf:proof}
(1) By {prf:ref}`prop-bounded-eigenfunctions` we may assume that $f$ is bounded. We may also assume that $f$ is measurable for
$\mathcal{A}$, because it is equal almost everywhere to a function of this kind ({prf:ref}`prop-almost-everywhere-equal-maps`) and the maps
$\varphi_t$ preserve $\mu$. There is a finite measure $\nu$ with the same null sets as $\mu$ ({prf:ref}`prop-s-finite-measures`(3)). Then
$c=\int|f|^2\,d\nu$ is a positive real number, and

$$
\chi(t)=\frac1c\int f(\varphi_t(x))\,\overline{f(x)}\,d\nu(x)\qquad\text{for every }t\in\mathbb{R}.
$$

The integrand is a bounded measurable function on $\mathbb{R}\times X$, and so $\chi$ is a Borel function by
{prf:ref}`lem-measures-of-sections`, applied to the positive and the negative parts of its real and its imaginary part. Since $\chi$ is a
homomorphism from $\mathbb{R}$ to the group of the complex numbers of modulus $1$, and both are Polish groups, $\chi$ is continuous
({prf:ref}`thm-automatic-continuity`). So the multiplications by the numbers $\chi(t)$ form a strongly continuous unitary group on the
Hilbert space $\mathbb{C}$. By Stone's theorem ({prf:ref}`thm-stone`(2)) it is of the form $e^{itA}$ with a self-adjoint operator $A$. The
domain of $A$ is dense ({prf:ref}`prop-strongly-continuous-group-properties`(3)), so it is the whole line, and $A$ is the multiplication by
a real number $\lambda$. Therefore $\chi(t)=e^{i\lambda t}$ ({prf:ref}`thm-stone`(3)). The number $\lambda$ is determined by the derivative
$i\lambda$ of $\chi$ at $0$.

(2) Let $f,g\in L^2(\mu)$ be eigenfunctions for $\lambda$ and $\lambda'$. Then
$\langle f,g\rangle=\langle U_tf,U_tg\rangle=e^{i(\lambda-\lambda')t}\langle f,g\rangle$ for every $t$, and for $\lambda\neq\lambda'$ there
is $t$ with $e^{i(\lambda-\lambda')t}\neq1$. So $\langle f,g\rangle=0$. Choose an eigenfunction of norm $1$ in $L^2(\mu)$ for each real
number that has one there. Any two of them have the distance $\sqrt2$, and a separable metric space contains only countable sets with this
property ({prf:ref}`thm-separable-metric-spaces`). If $\mu$ is finite, then every eigenvalue has an eigenfunction in $L^2(\mu)$ by
{prf:ref}`prop-bounded-eigenfunctions`.
:::

For an infinite measure the last claim in (2) fails. The flow $\varphi_t(x)=x+t$ on $\mathbb{R}$ preserves Lebesgue measure, and
$L^2(\mathbb{R})$ is separable, but every real number $\lambda$ is an eigenvalue with the eigenfunction $x\mapsto e^{i\lambda x}$.

An ergodic action can have no ergodic element ({prf:ref}`ex-translations-by-dense-subgroups`), and the map of an ergodic flow at a single
time need not be ergodic. The eigenvalues of the flow say for which times this happens.

:::{prf:theorem} Time maps of an ergodic flow
:label: thm-time-maps-of-ergodic-flows

Let $\varphi$ be a measurable flow on a probability space $(X,\mathcal{A},\mu)$ that is ergodic for $\mu$.

1. Let $t\in\mathbb{R}$ with $t\neq0$. The time map $\varphi_t$ is ergodic for $\mu$ if and only if the flow has no eigenvalue
   $\lambda\neq0$ with $\lambda t\in2\pi\mathbb{Z}$.
1. If $L^2(\mu)$ is separable, then $\varphi_t$ is ergodic for $\mu$ for all but countably many $t\in\mathbb{R}$.
:::

:::{prf:proof}
(1) Let $f$ be an eigenfunction for $\lambda\neq0$ with $\lambda t\in2\pi\mathbb{Z}$. Then $f\circ\varphi_t=f$ almost everywhere. The
function $f$ is not constant almost everywhere, since otherwise $e^{i\lambda s}=1$ for every $s\in\mathbb{R}$. So $\varphi_t$ is not ergodic
by {prf:ref}`thm-ergodicity-and-invariant-functions`(1).

Conversely let $\varphi_t$ not be ergodic. A set is almost invariant under $\varphi_t$ if and only if it is almost invariant under
$\varphi_{-t}=\varphi_t^{-1}$, and so we may assume that $t>0$. There is $A\in\mathcal{A}$ with $0<\mu(A)<1$ that is almost invariant under
$\varphi_t$. The function $g=1_A-\mu(A)$ satisfies $U_tg=g$, $\int g\,d\mu=0$, and $g\neq0$ in $L^2(\mu)$. The function $s\mapsto U_sg$ from
$\mathbb{R}$ to $L^2(\mu)$ is continuous ({prf:ref}`cor-koopman-group-of-a-flow`(1)), and it has the period $t$. For $n\in\mathbb{Z}$ let

$$
w_n=\frac1t\int_0^te^{-2\pi ins/t}\,U_sg\,ds\in L^2(\mu).
$$

For $r\in\mathbb{R}$ we have

$$
U_rw_n=\frac1t\int_0^te^{-2\pi ins/t}\,U_{s+r}g\,ds=e^{2\pi inr/t}\,\frac1t\int_r^{r+t}e^{-2\pi ins/t}\,U_sg\,ds=e^{2\pi inr/t}\,w_n ,
$$

because the integrand has the period $t$. So if $w_n\neq0$ for some $n\neq0$, then $\lambda=2\pi n/t$ is an eigenvalue of the flow with
$\lambda\neq0$ and $\lambda t\in2\pi\mathbb{Z}$. Suppose that $w_n=0$ for every $n\neq0$. The function $w_0$ is invariant under the flow,
and so it is constant by {prf:ref}`thm-ergodicity-and-fixed-vectors`. Its integral is
$\langle w_0,1\rangle=\frac1t\int_0^t\langle U_sg,1\rangle\,ds=0$, and hence $w_0=0$. So all Fourier coefficients

$$
\frac1t\int_0^te^{-2\pi ins/t}\,\langle U_sg,g\rangle\,ds=\langle w_n,g\rangle=0
$$

of the continuous function $s\mapsto\langle U_sg,g\rangle$ of period $t$ vanish. By {prf:ref}`thm-fourier-series-on-the-torus` for $d=1$ the
function is $0$. This contradicts its value $\|g\|_2^2>0$ at $s=0$.

(2) The set $\Lambda$ of the eigenvalues is countable by {prf:ref}`prop-eigenvalues-of-a-measurable-flow`(2). By (1) all $t$ for which
$\varphi_t$ is not ergodic are $0$ or of the form $2\pi k/\lambda$ with $k\in\mathbb{Z}$ and $\lambda\in\Lambda\setminus\{0\}$.
:::

For the flow $\varphi_t(u)=u+\pi(t)$ on $\mathbb{T}$ the eigenvalues are the numbers $2\pi n$ with $n\in\mathbb{Z}$, and $\varphi_t$ is
ergodic if and only if $t$ is irrational (see also {prf:ref}`ex-translations-by-dense-subgroups`(3) and
{prf:ref}`prop-eigenvalues-of-linear-flows`). The separability in (2) is necessary, as the fourth part of the following example shows.

:::{prf:example} Discontinuous representations, and a flow without ergodic time maps
:label: ex-koopman-representations

1. The group $\mathbb{R}$ acts on itself by the translations $\varphi_t(x)=x+t$. This is a measurable flow, and it preserves the counting
   measure $c$ on the Borel sets of $\mathbb{R}$, which is not s-finite. For $t\neq0$ we have
   $c(\varphi_t^{-1}(\{0\})\mathbin{\triangle}\{0\})=2$. So the Koopman representation on $L^2(c)$ is not strongly continuous.
1. Let $\theta\colon\mathbb{R}\to\mathbb{R}$ be a linear map of vector spaces over $\mathbb{Q}$ with $\theta(1)=0$ and
   $\theta(\sqrt2)=\frac12$. The group $\mathbb{R}$ acts on $\mathbb{T}$ by $(t,u)\mapsto u+\pi(\theta(t))$. All these maps are
   homeomorphisms that preserve the Haar measure $\lambda$, but the Koopman representation on $L^2(\lambda)$ is not strongly continuous.
1. The group $\mathbb{Q}$ with its usual topology, which is not a Baire space, acts on itself by the translations $x\mapsto q+x$. The map
   $(q,x)\mapsto q+x$ is measurable, and the counting measure $c$ on $\mathbb{Q}$ is $\sigma$-finite and invariant. For $q\neq0$ we have
   $c(\{q\}\mathbin{\triangle}\{0\})=2$. So the Koopman representation on $L^2(c)$ is not strongly continuous.
1. Let $b\colon\mathbb{R}\to b\mathbb{R}$ be the Bohr compactification of $\mathbb{R}$, and let $\lambda$ be the Haar measure on the compact
   group $b\mathbb{R}$ with $\lambda(b\mathbb{R})=1$. The flow $\varphi_t(u)=b(t)u$ on $b\mathbb{R}$ is ergodic for $\lambda$, but no time
   map $\varphi_t$ is ergodic for $\lambda$.
:::

:::{prf:proof}
(1) The counting measure on the Borel sets of $\mathbb{R}$ is not s-finite, because every point has the measure $1$, while for the sum of a
sequence of finite measures only countably many points have positive measure. The set $\varphi_t^{-1}(\{0\})\mathbin{\triangle}\{0\}$ is
$\{-t,0\}$. By {prf:ref}`prop-rules-for-the-koopman-representation`(2) this means that $\|U_t1_{\{0\}}-1_{\{0\}}\|_2^2=2$ for every
$t\neq0$.

(2) Such a map $\theta$ exists because the numbers $1$ and $\sqrt2$ are linearly independent over $\mathbb{Q}$ and belong to a basis of the
vector space $\mathbb{R}$ over $\mathbb{Q}$ ({prf:ref}`thm-existence-of-bases`). The Haar measure is invariant under translations. Let
$e_1(u)=e^{2\pi ix}$ for $u=\pi(x)$, and let $U_t$ be the Koopman operator for $t$. Then $U_te_1=e^{2\pi i\theta(t)}e_1$. Let
$q_1,q_2,\dots$ be rational numbers with $q_n\to\sqrt2$. For $t_n=\sqrt2-q_n$ we have $t_n\to0$ and $\theta(t_n)=\frac12$, and so
$U_{t_n}e_1=-e_1$ for every $n$.

(3) The sets with one element are closed and have no interior points in $\mathbb{Q}$, and $\mathbb{Q}$ is the union of countably many of
them. So it is not a Baire space. All subsets of $\mathbb{Q}$ and of $\mathbb{Q}\times\mathbb{Q}$ are measurable, because these sets are
countable. The function $\pi(q)1_{\{0\}}$ is the indicator function of $\{q\}$. Hence $\|\pi(q)1_{\{0\}}-1_{\{0\}}\|_2^2=2$ for every
$q\neq0$, and there are such $q$ in every neighbourhood of $0$.

(4) The Bohr compactification exists by {prf:ref}`thm-bohr-compactification`. The flow is continuous, and hence measurable
({prf:ref}`prop-continuous-flows-are-measurable`). The Haar measure $\lambda$ is finite and inner regular
({prf:ref}`prop-regular-measures`(3)), and the action of $b\mathbb{R}$ on itself by left translations is ergodic for $\lambda$ by
{prf:ref}`thm-translations-of-locally-compact-groups`. So the action of the dense subgroup $b(\mathbb{R})$ is ergodic by
{prf:ref}`thm-dense-subgroups-act-ergodically`, and this means that the flow is ergodic. Let $\kappa\in\mathbb{R}$. By
{prf:ref}`def-bohr-compactification` there is a continuous homomorphism $f$ from $b\mathbb{R}$ to the group of the complex numbers of
modulus $1$ with $f(b(t))=e^{i\kappa t}$ for every $t$. Then $f(\varphi_t(u))=e^{i\kappa t}f(u)$ for all $t$ and $u$, and so every
$\kappa\in\mathbb{R}$ is an eigenvalue of the flow. For $t\neq0$ take $\kappa=2\pi/t$. By {prf:ref}`thm-time-maps-of-ergodic-flows`(1) the
map $\varphi_t$ is not ergodic. For $t=0$ take $\kappa=1$. The function $f$ is continuous and not constant, and so it is not constant almost
everywhere, because nonempty open sets have positive Haar measure ({prf:ref}`prop-haar-measure-properties`(1)). Since $f\circ\varphi_0=f$,
the map $\varphi_0$ is not ergodic ({prf:ref}`thm-ergodicity-and-invariant-functions`(1)).
:::

% history

The operators $U_t$ of a flow go back to a note of Koopman of 1931 (p. 316 of {cite}`Koopman1931`). The history of the Koopman operator of a
single map, of the mean ergodic theorem, and of the eigenfunctions is told on [](#sec-koopman-operator-mean-ergodic-theorem). For
one-parameter groups of unitary operators on a separable Hilbert space, a theorem of von Neumann of 1932 says that measurability implies
strong continuity; Reed and Simon prove it (Theorem VIII.9 of {cite}`ReedSimon1980`). Zimmer's book considers a locally compact group with a
countable base that acts measurably on a space and preserves a finite measure. It notes that the operators on $L^2$ then form a measurable,
and hence a continuous, unitary representation (p. 21 of {cite}`Zimmer1984`). It also has {prf:ref}`thm-ergodicity-and-fixed-vectors` for
these actions and $p=2$, with the remark that the statement is no longer true for $\sigma$-finite invariant measures (Corollary 2.2.17 and
the text after it, p. 22 of {cite}`Zimmer1984`). Kechris uses the name Koopman representation for the actions of countable groups (p. 66 of
{cite}`Kechris2010`). Bekka and de la Harpe extend it to the actions of $\sigma$-compact locally compact groups that preserve only the null
sets, if the space $L^2$ is separable (p. 356 of {cite}`BekkaHarpe2020`).

For an ergodic flow on a space $\Omega$ of finite measure $m$, Hopf noted in 1932 that the time average of a function $f$ is the constant
$\frac1{m(\Omega)}\int f\,dm$ (formula (12), p. 98 of {cite}`Hopf1932TimeAverage`). {prf:ref}`thm-averaged-correlations-of-ergodic-flows` is
this statement after an integration against a second function. In a note of 1939 Garrett Birkhoff considers a semigroup of linear operators
of norm at most $1$ on a Euclidean space of finite or infinite dimension, for example on a Hilbert space. He proves that the averages of the
transforms of a vector converge, in a sense that he defines for this purpose, to the orthogonal projection of the vector onto the fixed
vectors, and he uses the point of the closed convex hull that is nearest to the origin (pp. 625–627 of {cite}`Birkhoff1939`).
{prf:ref}`thm-mean-ergodic-theorem-for-semigroups` follows from his lemmas. In the note after it Alaoglu and Birkhoff announced an extension
to Banach spaces. They consider a semigroup of operators of norm at most $1$ on a uniformly convex space, and state that the closed convex
hull of every orbit contains a fixed point, namely the point of the hull that is nearest to the origin (Theorem 2, p. 628 of
{cite}`AlaogluBirkhoff1939`). They also remark that for semigroups that are not commutative the hull can contain more than one fixed point
(p. 629 of {cite}`AlaogluBirkhoff1939`). The proofs are in their paper of 1940. They say there that this use of the nearest point is the
crux of an argument of Wiener (Theorem 4 and footnote 12, p. 299 of {cite}`AlaogluBirkhoff1940`). This is his proof, printed in 1939, of the
mean ergodic theorem for an invertible map that preserves a finite measure: the norms of the averages over the first $2^k$ powers of the map
decrease, and suitable translates of such averages converge to an invariant function (Theorem I, p. 1, and pp. 5–8 of {cite}`Wiener1939`).
As a generalisation of Birkhoff's theorem Alaoglu and Birkhoff show that the hull contains only one fixed point if the unit sphere of the
space has, in addition, no sharp edges. Their examples are the spaces $L^p$ with $p>1$ and the Euclidean spaces of any dimension (Theorem 2,
p. 297, and Theorem 6, its corollary, and footnote 14, p. 301 of {cite}`AlaogluBirkhoff1940`). For the continuous unitary representations of
a $\sigma$-compact locally compact group on a separable infinite-dimensional Hilbert space, Bergelson and Rosenblatt recall in 1988, under
the name of the ergodic theorem, that the closed convex hull of every orbit contains exactly one fixed vector (p. 65, and Remark 1.12, p. 71
of {cite}`BergelsonRosenblatt1988`). That a contraction of a Hilbert space and its adjoint have the same fixed vectors is used by Riesz and
Nagy in their proof of the mean ergodic theorem for the powers of one contraction (Section 144 of {cite}`RieszNagy1990`).

Koopman showed that the modulus of an eigenfunction of a flow is invariant, that one may take it to be $1$ if only the constant functions
are invariant, and that a product of powers of such eigenfunctions is an eigenfunction for the corresponding integral combination of the
eigenvalues (p. 318 of {cite}`Koopman1931`). Von Neumann, who refers to Koopman, added in 1932 for ergodic flows on a space of finite
measure that the eigenvalues are simple, and stated that they form a group (Satz 4 and the text around it, pp. 624–625 of
{cite}`vonNeumann1932Operatorenmethode`). Pugh and Shub proved in 1971 that for an ergodic action of $\mathbb{R}^k$ on a space of finite
measure, with a separable space $L^2$ on which the action is continuous, all elements outside a countable family of hyperplanes are ergodic
(Theorem 1, p. 116 of {cite}`PughShub1971`). For $k=1$ this is {prf:ref}`thm-time-maps-of-ergodic-flows`(2). They say that the proof of this
case was given to them by J. Auslander and Parthasarathy (p. 115 of {cite}`PughShub1971`).

% formalisation-note

The formalisation links on this page point to Mathlib and to Tau Ceti. In Mathlib the action of a group or a monoid on the spaces $L^p(\mu)$
is in the directory `Mathlib/MeasureTheory/Function/LpSpace`, in the files `DomAct/Basic.lean` and `DomAct/Continuous.lean`, and the joint
continuity of the composition with a continuous measure-preserving map is in `ContinuousCompMeasurePreserving.lean` there. The monoid with
the reversed multiplication acts there, so that no inverse is needed. The class of the measurable flows is in
`Mathlib/MeasureTheory/Group/Arithmetic.lean` (all by Yury Kudryashov). In Tau Ceti the Koopman operators of a measurable action of
$\mathbb{R}$, with the continuity in measure and the strong continuity, are in `Koopman.lean` of the directory
`TauCeti/Dynamics/Ergodic/Action`. The ergodicity by fixed vectors and the averaged correlations are in `MeanErgodic.lean`, and the
eigenfunctions are in `Eigenfunction.lean` of the same directory, where the eigenvalue of a function is written as $e^{2\pi iat}$, so that
$\lambda=2\pi a$. The measurability of a continuous flow is in `TauCeti/Dynamics/Flow/InvariantProbabilities/Basic.lean`, and the
representation for continuous flows is in `TauCeti/Dynamics/Flow/LpKoopman.lean`. The other files are in the directory
`TauCeti/RepresentationTheory/Continuous`: the representation of a group is in `LpKoopman.lean`, the operators of a monoid are in
`LpKoopman/Pullback.lean`, and the closed convex hulls of the orbits of a monoid of isometric operators are in
`Unitary/OrbitConvexHull.lean`. The file `LpKoopman/Measurable.lean` has the strong continuity for the measurable actions of all topological
groups that are Baire spaces, if the measure is s-finite and separable (all by the Tau Ceti contributors). For measures that are not
separable the strong continuity is there only for $\mathbb{R}$, with a proof by Lebesgue's theorem on the differentiation of integrals over
intervals. The countably generated $\sigma$-algebra in the proof of {prf:ref}`thm-koopman-representations-of-measurable-actions` and the
theorem on time maps are not in these files.
