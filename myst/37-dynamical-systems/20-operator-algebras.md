(sec-operator-algebras)=
# Automorphism groups of C*-algebras

Automorphism groups of separable C*-algebras, with the point-norm topology
($\alpha_i\to\alpha$ if and only if $\alpha_i(a)\to\alpha(a)$ in norm for
every $a$), are Polish groups. For Kirchberg algebras and AF algebras their
universal minimal flows reduce to classification invariants, because a large
normal subgroup of approximately inner automorphisms is extremely amenable
and can be divided out ({prf:ref}`prop-ea-normal`). A *Kirchberg
algebra* is a non-zero separable, simple, nuclear, purely infinite C*-algebra
(see {prf:ref}`def-nuclear` and {prf:ref}`def-purely-infinite`). The
results in this section are taken from preprints of Lupini posted on
Zenodo {cite}`LupiniCuntz2026,LupiniStable2026,LupiniUnital2026`; they have
not been refereed.

:::{prf:theorem} {cite:t}`LupiniCuntz2026`
:label: thm-lupini-cuntz

Let $\mathcal{O}_2$ be the Cuntz algebra, $\mathcal{K}$ the algebra of
compact operators and $D=\mathcal{O}_2\otimes\mathcal{K}$, with minimal
unitisation $D^+$.

1. The group $U_1(D)=\{u\in U(D^+) : u-1\in D\}$, with the norm topology,
   is extremely amenable.
2. For every pure state $\varphi$ of $\mathcal{O}_2$, the stabiliser
   $\{\alpha\in\mathrm{Aut}(\mathcal{O}_2) : \varphi\circ\alpha=\varphi\}$, with
   the point-norm topology, is extremely amenable.
3. With the point-norm topology, $M(\mathrm{Aut}(\mathcal{O}_2))$ is the
   state space $S(\mathcal{O}_2)$, with the weak* topology and the action
   $\alpha\cdot\rho=\rho\circ\alpha^{-1}$.
4. With the norm topology, $M(U(D^+))$ is the circle $\mathbb{T}$, on which
   $U(D^+)$ acts through the scalar character of $D^+$.

:::

:::{prf:proof}
This is {prf:ref}`thm-cu-main`.
:::

The proof is in [](#sec-proofs-cuntz).

:::{prf:remark}
:label: rem-lupini-cuntz

Since $\mathcal{O}_2$ is strongly self-absorbing and its state space is not a
point, part (3) answers negatively a question of Eagle, Farah, Hart, Kadets,
Kalashnyk and Lupini, whether the automorphism group of every strongly
self-absorbing C*-algebra is extremely amenable. Alekseev, Schmidt and Thom
asked, as a case of a conjecture of theirs, whether
$U((\mathcal{O}_n\otimes\mathcal{K})^+)$ is amenable in the norm topology;
parts (1) and (4) answer this affirmatively for $n=2$ {cite}`LupiniCuntz2026`,
and {prf:ref}`thm-lupini-stable-norm` below answers it for every $n$.
Part (3) is obtained from part (2) as in
{prf:ref}`prop-coprecompact-ea`: the stabiliser of a pure state is a
co-precompact subgroup whose completion is the whole state space.
:::

:::{prf:theorem} {cite:t}`LupiniStable2026,LupiniCuntz2026`
:label: thm-lupini-stable

Let $A$ be a stable Kirchberg algebra, and let $N_A$ be the closure in
$\mathrm{Aut}(A)$ of the automorphisms $\mathrm{Ad}(u)$, for $u$ a unitary of
the multiplier algebra of $A$.

1. The group $N_A$ is extremely amenable, and the map
   $\mathrm{Aut}(A)\to KL(A,A)^\times$ to the group of invertible elements of
   $KL(A,A)$ is continuous, open and surjective, with kernel $N_A$. Hence
   $M(\mathrm{Aut}(A))$ is $M(KL(A,A)^\times)$ with $\mathrm{Aut}(A)$ acting
   through this map, and the two groups have the same Bohr compactification.
   No UCT assumption is needed.
2. If $A$ satisfies the UCT, the same holds with $KL(A,A)^\times$ replaced
   by the automorphism group of total K-theory $\underline{K}(A)$ with its
   coefficient operations, with the topology of pointwise convergence.
3. If $A$ satisfies the UCT and the groups $G_i=K_i(A)$ are finitely
   generated, then the quotient group in (2) is countable and discrete, and it
   is finite exactly when the free ranks of $G_0$ and $G_1$ are at most one. In
   that case $M(\mathrm{Aut}(A))$ is the translation flow of this finite group,
   of order
   $|\mathrm{Aut}(G_0)|\,|\mathrm{Aut}(G_1)|\,|\mathrm{Ext}(G_0,G_1)|\,|\mathrm{Ext}(G_1,G_0)|$;
   otherwise $M(\mathrm{Aut}(A))$ is not metrizable. Moreover,
   $\mathrm{Aut}(A)$ is amenable if and only if both free ranks are at most
   one.

Part (3) is proved in {cite}`LupiniCuntz2026`, except for the amenability
criterion, which is proved in {cite}`LupiniStable2026`.
:::

:::{prf:proof}
Part (1) is {prf:ref}`thm-st-kk`; whirly amenability of $N_A$ implies its
extreme amenability. Part (2) is {prf:ref}`cor-st-closed-preimages` with
$L=Q_A$. For part (3), the quotient in (2) is the group $Q_B$ of
{prf:ref}`thm-cu-stable-general`, and {prf:ref}`prop-cu-finite-k`
shows that it is countable and discrete, finite exactly when both free ranks
are at most one, and gives the order of the finite group and the
nonmetrizability in the other case. When $Q_B$ is finite,
$M(\mathrm{Aut}(A))$ is the translation flow of $Q_B$, by
{prf:ref}`thm-cu-stable-general` and {prf:ref}`prop-ea-normal`.
Finally, $\mathrm{Aut}(A)$ is amenable if and only if
$\mathrm{Aut}(K_0(A))$ and $\mathrm{Aut}(K_1(A))$ are, by
{prf:ref}`cor-st-amenability-k-groups`; for finitely generated groups
this means that both free ranks are at most one, as recorded in
[](#sec-st-computations).
:::

The proof is in [](#sec-proofs-stable-kirchberg).

:::{prf:example}
:label: ex-lupini-stable-cuntz

For $2\leq n<\infty$, the stabilised Cuntz algebra $\mathcal{O}_n\otimes\mathcal{K}$
satisfies the UCT, with $K_0=\mathbb{Z}/(n-1)$ and $K_1=0$. When $K_1(A)=0$
the total K-theory quotient reduces to $\mathrm{Aut}(K_0(A))$, so
$M(\mathrm{Aut}(\mathcal{O}_n\otimes\mathcal{K}))$ is the translation flow of
the group $(\mathbb{Z}/(n-1))^\times$ of units of $\mathbb{Z}/(n-1)$; for
$\mathcal{O}_\infty\otimes\mathcal{K}$, where $K_0=\mathbb{Z}$, it is the
two-point group $\{1,-1\}$ {cite}`LupiniCuntz2026`. In particular, the automorphism groups of $\mathcal{O}_2\otimes\mathcal{K}$ and
$\mathcal{O}_3\otimes\mathcal{K}$ are extremely amenable.
:::

:::{prf:proof}
By {prf:ref}`cor-cu-k1zero` the quotient is $\mathrm{Aut}(K_0(A))$ when
$K_1(A)=0$, and {prf:ref}`cor-cu-cuntz-stable` computes the universal
minimal flows: $(\mathbb{Z}/(n-1))^\times$ for $2\leq n<\infty$, and
$\{1,-1\}$ for $\mathcal{O}_\infty\otimes\mathcal{K}$. For $n=2$ and $n=3$ the
group $(\mathbb{Z}/(n-1))^\times$ is trivial.
:::

The proof is in [](#sec-proofs-cuntz).

:::{prf:theorem} {cite:t}`LupiniStable2026`
:label: thm-lupini-stable-geometric

Let $B$ be a stable Kirchberg algebra whose automorphism group is extremely
amenable, such as $\mathcal{O}_2\otimes\mathcal{K}$. For a nonempty finite set
$I$ and for the Cantor set $X$,

$$
\begin{gathered}
M(\mathrm{Aut}(c_0(I,B)))\cong\mathrm{Sym}(I),\qquad
M(\mathrm{Aut}(c_0(\mathbb{N},B)))\cong\mathrm{LO}(\mathbb{N}),\\
M(\mathrm{Aut}(C(X)\otimes B))\cong\Phi(X),
\end{gathered}
$$

with the actions induced by permutations of the summands and by
homeomorphisms of $X$.
:::

:::{prf:proof}
By {prf:ref}`prop-st-direct-sum`,
$M(\mathrm{Aut}(c_0(I,B)))\cong M(\mathrm{Sym}(I))$. For finite $I$ this is
$\mathrm{Sym}(I)$, as for every compact group
({prf:ref}`prop-ea-normal`), and for $I=\mathbb{N}$ it is
$\mathrm{LO}(\mathbb{N})$ by {prf:ref}`thm-glasner-weiss`. By
{prf:ref}`prop-st-field`,
$M(\mathrm{Aut}(C(X)\otimes B))\cong M(\mathrm{Homeo}(X))$, which is $\Phi(X)$
for the Cantor set $X$ by {prf:ref}`thm-gw-cantor`.
:::

The proof is in [](#sec-proofs-stable-kirchberg).

:::{prf:theorem} {cite:t}`LupiniStable2026`
:label: thm-lupini-stable-norm

Let $C$ be a unital C*-algebra, let $B=C\otimes\mathcal{K}$, with minimal
unitisation $B^+$, and give $U(B^+)$ the norm topology. Then $U(B^+)$ is
amenable if and only if $B$ is nuclear. If $C$ is nuclear, then

$$
M(U(B^+))\cong\mathbb{T}\times M(K_1(C)),
$$

with $K_1(C)$ discrete, and $U(B^+)$ acting through the scalar character of
$B^+$ and the $K_1$-class. For $C=\mathcal{O}_n$, where $K_1=0$, this gives
$M(U((\mathcal{O}_n\otimes\mathcal{K})^+))\cong\mathbb{T}$ for every $n$.
:::

:::{prf:proof}
The first two assertions are {prf:ref}`thm-st-nuclear-norm`. For
$C=\mathcal{O}_n$ one has $K_1(\mathcal{O}_n)=0$ {cite}`Cuntz1981`, so the
second factor is a point.
:::

The proof is in [](#sec-proofs-stable-kirchberg).

:::{prf:theorem} {cite:t}`LupiniUnital2026`
:label: thm-lupini-unital

Let $A$ be a unital Kirchberg algebra, let $N^0_A$ be the closure of the
group of automorphisms $\mathrm{Ad}(u)$ with $u$ in the identity component
of the unitary group of $A$, and let $q\colon\mathrm{Aut}(A)\to
Q^0_A=\mathrm{Aut}(A)/N^0_A$ be the quotient map. Then

$$
M(\mathrm{Aut}(A))\cong S(A)\times M(Q^0_A),
\qquad \alpha\cdot(\rho,x)=(\rho\circ\alpha^{-1},q(\alpha)x),
$$

and $M(N^0_A)=S(A)$. No UCT assumption is needed. If $A$ satisfies the UCT
and $K_1(A)=0$, then $Q^0_A$ is the group of automorphisms of $K_0(A)$
fixing the class of the unit, with the topology of pointwise convergence.
:::

:::{prf:proof}
This is part of {prf:ref}`thm-un-main-kirchberg`.
:::

The proof is in [](#sec-proofs-unital-kirchberg-af).

:::{prf:theorem} {cite:t}`LupiniUnital2026`
:label: thm-lupini-af

Let $A$ be a separable unital AF algebra with no nonzero finite-dimensional
representations, and let $\Gamma_A$ be the group of automorphisms of the
scaled dimension group $(K_0(A),K_0(A)^+,[1_A])$, with the topology of
pointwise convergence. Then the closure of the group of inner automorphisms of
$A$ is extremely amenable, and $M(\mathrm{Aut}(A))$ is $M(\Gamma_A)$ with
$\mathrm{Aut}(A)$ acting through $\alpha\mapsto K_0(\alpha)$
({prf:ref}`cor-af-automorphisms`). This applies to
every infinite-dimensional simple separable unital AF algebra. The hypothesis
on representations cannot be dropped: for the matrix algebra $M_d(\mathbb{C})$
with $d\geq2$ the group $\Gamma_A$ is trivial, while $\mathrm{Aut}(A)$ is the
nontrivial compact group $PU(d)$.
:::

:::{prf:proof}
The first assertions, including the case of infinite-dimensional simple
separable unital AF algebras, are {prf:ref}`thm-un-main-af`. Let
$A=M_d(\mathbb{C})$ with $d\geq2$. Its scaled dimension group is
$(\mathbb{Z},\mathbb{Z}_{\geq0},d)$, whose only automorphism is the identity,
so $\Gamma_A$ is trivial. Every automorphism of $M_d(\mathbb{C})$ is inner, so
$\mathrm{Aut}(A)=PU(d)$, and {prf:ref}`prop-un-finite-simple-sum`, with
a single summand, gives $M(\mathrm{Aut}(A))\cong PU(d)$, which is not a
point.
:::

The proof is in [](#sec-proofs-unital-kirchberg-af).

:::{prf:remark}
:label: rem-lupini-unital

For $A=\mathcal{O}_2$ the group $Q^0_A$ is trivial, and
{prf:ref}`thm-lupini-unital` recovers part (3) of
{prf:ref}`thm-lupini-cuntz`. The same holds for $\mathcal{O}_n$ with
$3\leq n\leq\infty$, and for every purely infinite strongly self-absorbing
C*-algebra $A$: then $\mathrm{Aut}(A)=N^0_A$ and
$M(\mathrm{Aut}(A))\cong S(A)$. For separable stable AF algebras $B$, the map
$\mathrm{Aut}(B)\to\mathrm{Aut}(K_0(B),K_0(B)^+)$ is continuous, open and
surjective with extremely amenable kernel, so $M(\mathrm{Aut}(B))$ is again
computed from the ordered $K_0$-group {cite}`LupiniStable2026`; see also {prf:ref}`cor-af-automorphisms`. The proofs give more
{cite}`LupiniUnital2026`. In the AF case the unitary group, in the norm
topology, and the inner automorphism group are *whirly amenable*, a
property stronger than extreme amenability. In the Kirchberg case $N^0_A$ is
not amenable; the whirly amenable kernel is the stabiliser in $N^0_A$ of a
pure state, and the state space, the universal minimal flow of $N^0_A$,
accounts for the rest.
:::
