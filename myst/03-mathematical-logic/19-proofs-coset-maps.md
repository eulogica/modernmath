(sec-proofs-coset-maps)=
# Proofs: coset maps and the Saint Raymond rank

This section continues [](#sec-proofs-polish-subgroups). It
reproduces Sections 7 and 8 of the paper {cite}`LupiniPolishSubgroupsArXiv2026`,
in its second arXiv version, with the conventions described there.

(sec-cc-coset-maps)=
## Coset maps and canonical approximations

Potential complexity translates Borel reductions of coset relations
into bounds for the subgroups themselves. The first consequence
requires only an injection of coset spaces; preservation of an
individual canonical stage requires more structure.

:::{prf:corollary} Coset injections and bijections
:label: cor-cc-coset-bijection

Let $G,H$ be Polish groups and let $N\leq G$, $M\leq H$ be
Polish subgroups. Suppose that a Borel function $f:G\to H$
induces an injection

$$
 \overline f:G/N\longrightarrow H/M,
 \qquad gN\longmapsto f(g)M.
$$

Then, for every $1\leq\alpha<\omega_1$ and

$$
 \Gamma\in
 \{\boldsymbol{\Sigma}^0_\alpha,\boldsymbol{\Pi}^0_\alpha,
 D(\boldsymbol{\Pi}^0_\alpha)\},
$$

one has

$$
 M\in\Gamma(H)
 \quad\Longrightarrow\quad N\in\Gamma(G).
$$

In particular, if $\overline f$ is bijective, then

$$
 N\in\Gamma(G)
 \quad\Longleftrightarrow\quad M\in\Gamma(H).
$$

:::

:::{prf:proof}

Put $E=E_N^G$ and $F=E_M^H$. The injection hypothesis means
exactly that $f$ is a Borel reduction from $E$ to $F$.
If $M\in\Gamma(H)$, then
$F\in\Gamma(H^2)$ by continuity of
$(u,v)\mapsto u^{-1}v$. Hence $E$ is potentially
$\Gamma$, and {prf:ref}`thm-cc-polishable-complexity` gives
$N\in\Gamma(G)$.

Now suppose that $\overline f$ is bijective, so the range of
$f$ meets every $F$-class. The relation $E$ is idealistic,
since it is the orbit relation of the continuous action
$n\cdot x=xn^{-1}$ of the Polish group $N$ on $G$.
Equivalently, its cosets carry the comeager filters transported
from $N$. The classwise lifting theorem for idealistic
equivalence relations, in the form
(Corollary 3.8 of {cite}`BergfalkLupiniPanagiotopoulos2024b`) of the Kechris–Macdonald theorem,
whose target relation $F=E_M^H$ is Borel since $M$ is Polish,
supplies a Borel lift $g:H\to G$ of $\overline f^{-1}$.
In particular,

$$
 f(g(h))\,F\,h\quad(h\in H),\qquad
 g(f(x))\,E\,x\quad(x\in G),
$$

and $g$ is a Borel reduction from $F$ to $E$.
Applying the first assertion to $f$ and $g$ proves the equivalence.
:::

The complexity invariance in {prf:ref}`cor-cc-coset-bijection`
does not imply that the given map preserves the individual
Solecki subgroups. Recall that $s_0^N(G)=\overline N^{\,G}$.

:::{prf:example} Coset bijections need not preserve Solecki stages
:label: ex-cc-solecki-coset-swap

There exist a locally compact Polish abelian group $G$, a Polish
subgroup $N$, and a Borel involution $f:G\to G$ fixing $N$ pointwise
and inducing a bijection of $N$-cosets, such that

$$
 f(s_0^N(G))\ne s_0^N(G).
$$

This failure persists after passing to coset spaces or saturating
the image by $N$.
:::

:::{prf:proof}

Take

$$
 G=\mathbb R\times\mathbb Z/2\mathbb Z,\qquad
 N=\mathbb Q\times\{0\},\qquad S=s_0^N(G)=\mathbb R\times\{0\}.
$$

The countable subgroup $N$ is Polish in its discrete topology.
Put $a=(\sqrt2,0)$, $b=(0,1)$, $C=a+N$, and $D=b+N$, and define

$$
 f(x)=
 \begin{cases}
  x+b-a,&x\in C,\\
  x+a-b,&x\in D,\\
  x,&x\notin C\cup D.
 \end{cases}.
$$

The sets $C,D$ are disjoint Borel cosets, neither equal to $N$.
The map swaps them by translations and fixes every other coset
pointwise. Thus $f$ is a Borel involution, fixes $N$ pointwise,
and induces a coset bijection. Nevertheless

$$
 f(S)=(S\setminus C)\cup D\ne S.
$$

Since the displayed image is already $N$-saturated, saturation
does not repair the failure.

In fact $f(x-n)=f(x)-n$ for every $x\in G$ and $n\in N$.
For the action $n\cdot x=x-n$, its action cocycle

$$
 (n,x)\longmapsto f(x)-f(x-n)=n
$$

is continuous as a map $N\times G\to N$.
Even continuity of the action cocycle everywhere does not
force preservation of the Solecki stages.
:::

More generally, the same construction applies to any intermediate
Solecki subgroup $N\subsetneq s_\alpha^N(G)\subsetneq G$:
swap an $N$-coset inside it with one outside it, fixing $N$.
For nonabelian groups, the left translation $x\mapsto ba^{-1}x$
maps $aN$ onto $bN$. Thus the same construction works with left
cosets and is not confined to the zero stage.

Coset injections do not increase the Solecki rank
$\operatorname{rank}_{\mathrm{Sol}}$ defined in
[](#sec-cc-solecki).

:::{prf:corollary} Solecki rank under coset injections
:label: cor-cc-solecki-rank-borel

Let $N\leq G$ and $M\leq H$ be Polish subgroups of arbitrary
Polish groups. Suppose that a Borel function $f:G\to H$ induces
an injection $\overline f:G/N\to H/M$, $gN\mapsto f(g)M$. Then

$$
 \operatorname{rank}_{\mathrm{Sol}}(N,G)
 \leq \operatorname{rank}_{\mathrm{Sol}}(M,H).
$$

If $\overline f$ is bijective, then the Solecki ranks are equal.
:::

:::{prf:proof}

The injection hypothesis means that $f$ is a Borel reduction from
$E_N^G$ to $E_M^H$.
Put $\rho=\operatorname{rank}_{\mathrm{Sol}}(M,H)$ and
$\xi=1+\rho+1$. By {prf:ref}`thm-cc-characterize-solecki`,
$M=s_\rho^M(H)\in\boldsymbol{\Pi}^0_\xi(H)$, so $E_M^H\in\boldsymbol{\Pi}^0_\xi(H^2)$.
The reduction and {prf:ref}`prop-cc-criterion`
give $N\in\boldsymbol{\Pi}^0_\xi(G)$. Minimality in {prf:ref}`thm-cc-characterize-solecki`
therefore gives $s_\rho^N(G)=N$, proving the inequality.
For a coset bijection, the inverse admits a Borel lift by
{prf:ref}`cor-cc-coset-bijection`; apply the inequality in
both directions.
:::

:::{prf:corollary} Nonnormal subgroups and compatible lifts
:label: cor-cc-solecki-nonnormal

Let $N\leq G$ and $M\leq H$ be Polish subgroups of arbitrary
Polish groups. Suppose that a Borel function $f:G\to H$ satisfies

$$
 f(N)\subseteq M,\qquad
 f(xy)M=f(x)f(y)M\quad(x,y\in G).
$$ (eq-cc-coset-multiplicativity)

The expression $f(x)f(y)M$ denotes a left coset in $H$;
no multiplication on $H/M$ is being defined.
Write $S_\alpha=s_\alpha^N(G)$ and $T_\alpha=s_\alpha^M(H)$.
Then:

1. The function $f$ induces a well-defined pointed map
   
   
   $$
    F:G/N\longrightarrow H/M,\qquad
    xN\longmapsto f(x)M,
   $$
   
   
   and, for every $\alpha<\omega_1$,
   
   
   $$
    f(S_\alpha)\subseteq T_\alpha,\qquad
    F(S_\alpha/N)\subseteq T_\alpha/M.
   $$ (eq-cc-nonnormal-stage-inclusion)
   
   
2. The map $F$ is injective if and only if $f^{-1}(M)=N$.
   In that case its restrictions to the displayed stage coset
   spaces are injective, and the rank inequality of
   {prf:ref}`cor-cc-solecki-rank-borel` applies.
3. Suppose that $F$ is bijective and its inverse has a Borel
   lift $g:H\to G$ satisfying
   
   
   $$
    g(M)\subseteq N,\qquad
    g(hk)N=g(h)g(k)N\quad(h,k\in H).
   $$
   
   
   Then, for every $\alpha<\omega_1$,
   
   
   $$
   \begin{aligned}
   F(S_\alpha/N)=T_\alpha/M,
   \end{aligned}
   $$ (eq-cc-nonnormal-stage-quotient)

   $$
   \begin{aligned}
   f^{-1}(T_\alpha)=S_\alpha,\qquad
    f(S_\alpha)M=T_\alpha.
   \end{aligned}
   $$ (eq-cc-nonnormal-stage-equality)
   
   
   If $f:G\to H$ itself is surjective, then
   $f(S_\alpha)=T_\alpha$.

:::

:::{prf:proof}

For $n\in N$ and $x\in G$, the assumptions give
$f(xn)M=f(x)f(n)M=f(x)M$. Also $f(1_G)\in M$.
Thus $F$ is well-defined and pointed.

Fix $\alpha$, put $\xi=1+\alpha+1$, and set
$K=f^{-1}(T_\alpha)$. This is a Borel subgroup containing $N$.
Indeed, {eq}`eq-cc-coset-multiplicativity` gives
$f(xy)\in f(x)f(y)M$, so $K$ is closed under products because
$M\leq T_\alpha$. Applying the same identity to $xx^{-1}$ gives
$f(x)f(x^{-1})\in M$, since $f(1_G)\in M$. Thus $x\in K$
implies $x^{-1}\in K$.
Next apply the identity to $y=x(x^{-1}y)$ and multiply the
resulting coset equality on the left by $f(x)^{-1}$. This gives

$$
 f(x^{-1}y)M=f(x)^{-1}f(y)M.
$$ (eq-cc-nonnormal-difference)

Consequently,

$$
 x^{-1}y\in K
 \quad\Longleftrightarrow\quad
 f(x)^{-1}f(y)\in T_\alpha.
$$

Thus $f$ reduces $E_K^G$ to $E_{T_\alpha}^H$.
By {prf:ref}`thm-cc-characterize-solecki`, $T_\alpha\in\boldsymbol{\Pi}^0_\xi(H)$.
{prf:ref}`prop-cc-criterion`, applied to the Borel subgroup $K$,
yields $K\in\boldsymbol{\Pi}^0_\xi(G)$. The minimality assertion of
{prf:ref}`thm-cc-characterize-solecki` concerns arbitrary
subgroups in this class, and gives $S_\alpha\subseteq K$.
This proves Item (1).

The fibre of $F$ over the distinguished coset is represented
by $f^{-1}(M)$. Equation {eq}`eq-cc-nonnormal-difference` gives

$$
 x^{-1}y\in f^{-1}(M)
 \quad\Longleftrightarrow\quad f(x)^{-1}f(y)\in M.
$$

Thus $F$ is injective exactly when $f^{-1}(M)=N$, proving Item (2).

For Item (3), apply Item (1) to both $f$ and $g$. The fact
that their induced coset maps are inverse gives
{eq}`eq-cc-nonnormal-stage-quotient`. Since the stages contain
$N$ and $M$, respectively, this equality gives both identities
in {eq}`eq-cc-nonnormal-stage-equality`. If $f$ itself is
surjective, the preimage equality gives literal equality of the
stage images.
:::

:::{prf:corollary} Normal subgroups and quotient homomorphisms
:label: cor-cc-solecki-isomorphism

Let $G,H$ be arbitrary Polish groups, and let $N\lhd G$,
$M\lhd H$ be normal Polish subgroups. Suppose that a Borel
function $f:G\to H$ induces a group homomorphism

$$
 \varphi:G/N\longrightarrow H/M.
$$

For $\alpha<\omega_1$, write
$S_\alpha=s_\alpha^N(G)$ and $T_\alpha=s_\alpha^M(H)$.
Then the following hold.

1. For every $\alpha<\omega_1$,
   
   
   $$
    f(S_\alpha)\subseteq T_\alpha,\qquad
    \varphi(S_\alpha/N)\subseteq T_\alpha/M.
   $$ (eq-cc-solecki-hom-inclusion)
   
   
2. If $\varphi$ is injective, its restriction is an injective
   homomorphism $S_\alpha/N\to T_\alpha/M$ for every $\alpha$, and
   
   
   $$
    \operatorname{rank}_{\mathrm{Sol}}(N,G)
    \le \operatorname{rank}_{\mathrm{Sol}}(M,H).
   $$ (eq-cc-solecki-rank-monotonicity)
   
   
3. If $\varphi$ is an isomorphism, then
   
   
   $$
    \varphi(S_\alpha/N)=T_\alpha/M
   $$ (eq-cc-solecki-quotient-isomorphism)
   
   
   and, equivalently,
   
   
   $$
    f^{-1}(T_\alpha)=S_\alpha,\qquad
    f(S_\alpha)M=T_\alpha.
   $$ (eq-cc-solecki-lift-saturation)
   
   
   If in addition $f:G\to H$ is surjective, then
   $f(S_\alpha)=T_\alpha$ for every $\alpha$.

In Item (2), injectivity of $\varphi$ alone does not imply Item (3),
or equality of the stage preimages.
:::

The abelian instance of Item (1) is
Theorem 4.17, p. 23 of {cite}`Lupini2024Heart`.

:::{prf:proof}

Conjugations preserve the distinguished normal subgroups and
therefore their canonical Solecki stages. Thus $S_\alpha$
and $T_\alpha$ are normal.

The quotient homomorphism assumption gives
$f(N)\subseteq M$ and
$f(xy)M=f(x)f(y)M$. Item (1) follows from
{prf:ref}`cor-cc-solecki-nonnormal`(1).
For an injective quotient homomorphism, $f^{-1}(M)=N$;
the restrictions are injective homomorphisms, and
{prf:ref}`cor-cc-solecki-rank-borel` gives Item (2).

If $\varphi$ is an isomorphism, its inverse has a Borel lift
by the classwise lifting argument in
{prf:ref}`cor-cc-coset-bijection`. Since the inverse is also
a quotient homomorphism, this lift satisfies the reverse
compatibility condition of
{prf:ref}`cor-cc-solecki-nonnormal`(3).
That result gives Item (3), including the assertion for a
surjective lift.

For the final assertion, take $G=\mathbb R$, $N=\{0\}$,
$H=\mathbb R^2$, $M=\mathbb Q^2$, and $f(x)=(x,\sqrt2x)$.
Then $f^{-1}(M)=\{0\}$, so the quotient homomorphism is injective,
but $T_0=\overline M=H$ and $S_0=\{0\}$, whence
$f^{-1}(T_0)=\mathbb R\ne S_0$.
:::

The next theorem gives the same list under a hypothesis on the coset
relation. Recall that an equivalence relation on a standard Borel
space is *classifiable by countable structures* if it Borel
reduces to isomorphism of countable structures in some countable
language, equivalently to isomorphism of binary relations on $\mathbb N$
(p. 62 of {cite}`Friedman2000`). To apply the results of Hjorth, Kechris, and
Louveau on orbit relations, we first replace the target by a Borel
orbit relation. For an equivalence relation $E$ on a standard Borel
space $X$, let $E^{+}$ be the equivalence relation on $X^{\mathbb N}$ given
by $(x_n)_n\mathrel{E^{+}}(y_n)_n$ if and only if every $x_n$ is
$E$-related to some $y_m$ and every $y_m$ is $E$-related to some
$x_n$. Friedman defines equivalence relations $T(\alpha)$, for
$\alpha<\omega_1$, by letting $T(0)$ be equality on $\mathbb N$,
$T(\alpha+1)=T(\alpha)^{+}$, and letting $T(\lambda)$ be the disjoint
sum of the relations $T(\alpha)$, $\alpha<\lambda$, at limits $\lambda$
(p. 62 of {cite}`Friedman2000`).

:::{prf:lemma}
:label: lem-cc-css-borel-target

Let $E$ be a Borel equivalence relation on a standard Borel space $X$.
If $E$ is classifiable by countable structures, then there are a
non-Archimedean Polish group $Q$, a standard Borel space $Y$ with a
Borel action of $Q$ whose orbit equivalence relation $F$ is Borel,
and a Borel reduction of $E$ to $F$.
:::

:::{prf:proof}

By Theorem 1.5 of {cite}`Friedman2000`, $E$ is Borel reducible to $T(\alpha)$
for some $\alpha<\omega_1$. It therefore suffices to show, by
induction on $\alpha$, that $T(\alpha)$ is Borel reducible to the
orbit relation $F_\alpha$ of a Borel action of a non-Archimedean
Polish group $Q_\alpha$ on a standard Borel space $Y_\alpha$, with
$F_\alpha$ Borel. For $\alpha=0$, let $Q_0$ be trivial and $Y_0=\mathbb N$.

Suppose that $f\colon X_\alpha\to Y_\alpha$ reduces $T(\alpha)$, on
its domain $X_\alpha$, to $F_\alpha$. Let $Q_{\alpha+1}$ be the
semidirect product $Q_\alpha^{\mathbb N}\rtimes S_\infty$, in which
$S_\infty$ permutes the coordinates, acting on $Y_\alpha^{\mathbb N}$ by

$$
 \bigl((q_n)_n,\pi\bigr)\cdot(y_n)_n
   =\bigl(q_{\pi^{-1}(n)}\cdot y_{\pi^{-1}(n)}\bigr)_n.
$$

This is a Borel action of a non-Archimedean Polish group: for
$k\in\mathbb N$ and an open subgroup $V$ of $Q_\alpha$, the elements with
$q_n\in V$ and $\pi(n)=n$ for $n<k$ form an open subgroup, and these
subgroups form a basis at the identity. Two sequences $(y_n)_n$ and
$(z_n)_n$ lie in the same orbit if and only if there is a bijection
$\pi$ of $\mathbb N$ with $z_n\mathrel{F_\alpha}y_{\pi^{-1}(n)}$ for every $n$,
that is, if and only if every $F_\alpha$-class contains as many
terms of $(y_n)_n$ as of $(z_n)_n$. Equivalently, for every $n$ the
sets $\{m:y_m\mathrel{F_\alpha}y_n\}$ and
$\{m:z_m\mathrel{F_\alpha}y_n\}$ have the same cardinality, and
likewise with the roles of the two sequences interchanged. For each
$k$, the condition that such a set has at least $k$ elements is
Borel, so the orbit relation $F_{\alpha+1}$ is Borel. Fix a surjection
$p\colon\mathbb N\to\mathbb N$ whose fibres are all infinite, and put
$g((x_n)_n)=(f(x_{p(n)}))_n$. Each $F_\alpha$-class meets a sequence
in the range of $g$ in either no term or infinitely many terms.
Hence $g((x_n)_n)$ and $g((x'_n)_n)$ lie in the same orbit if and only
if the terms of the two sequences meet the same $F_\alpha$-classes,
that is, if and only if $(x_n)_n\mathrel{T(\alpha+1)}(x'_n)_n$.

At a limit $\lambda$, with reductions
$f_\alpha\colon X_\alpha\to Y_\alpha$ for $\alpha<\lambda$, let
$Y_\lambda$ be the disjoint sum of the spaces $Y_\alpha$, and let the
non-Archimedean Polish group $Q_\lambda=\prod_{\alpha<\lambda}Q_\alpha$
act on $Y_\alpha$ through its $\alpha$-th coordinate. The orbit
relation is the disjoint sum of the relations $F_\alpha$, which is
Borel, and the disjoint sum of the maps $f_\alpha$ reduces
$T(\lambda)$ to it.
:::

:::{prf:theorem} Coset relations classifiable by countable structures
:label: thm-cc-countable-structures

Let $N$ be a nonopen Polish subgroup of a Polish group $G$.
Suppose that $E_N^G$ is classifiable by countable structures. Then

$$
 \ell_{\boldsymbol\Delta}(G/N)\in\omega_1[1/2].
$$ (eq-cc-countable-structures-list)

Conversely, every $\xi\in\omega_1[1/2]$ is realised by a nonopen
non-Archimedean Polish subgroup $N$ of $\mathbb Z^{\mathbb N}$
whose coset relation is classifiable by countable structures.

Moreover, for every Polish subgroup $K$ of $G$ with $N\leq K\leq G$,

$$
 N\in\boldsymbol\Sigma^0_3(K)
 \quad\Longrightarrow\quad
 \ell_{\boldsymbol\Delta}(K/N)\leq\tfrac12,
$$ (eq-cc-countable-structures-collapse)

equivalently, $N\in\Gamma_{1/2}(K)=\boldsymbol\Sigma^0_2(K)$.
:::

The first step of the proof shows that $E_N^K$ is Borel bireducible
with the orbit relation of a Polish $Q$-space, where $Q$ is
isomorphic to a closed subgroup of $S_\infty$. Applied with $K=G$,
this allows one to read off the list {eq}`eq-cc-countable-structures-list`
also from the potential-complexity classification
(Theorem 1 of {cite}`HKL1998`), together with
{prf:ref}`thm-cc-polishable-complexity`. We derive it instead from
{prf:ref}`thm-cc-complexity` and the relative collapse
{eq}`eq-cc-countable-structures-collapse`.

:::{prf:proof}

We first prove {eq}`eq-cc-countable-structures-collapse`.
The inclusion $K\to G$ is continuous and reduces $E_N^K$ to
$E_N^G$, so $E_N^K$ is classifiable by countable structures.
Since $N$ is Polish, $E_N^K$ is a Borel orbit equivalence
relation, induced by the continuous action $n\cdot x=xn^{-1}$.

By {prf:ref}`lem-cc-css-borel-target`, there are a non-Archimedean
Polish group $Q$, a standard Borel $Q$-space $Y$ whose orbit relation
$F$ is Borel, and a Borel reduction $f\colon K\to Y$ of $E_N^K$ to $F$.
Orbit equivalence relations are idealistic: on each orbit $xN$,
the subsets $A$ for which

$$
 \{n\in N:xn^{-1}\in A\}
$$

is meager in $N$ form the corresponding orbit $\sigma$-ideal,
independent of the representative $x$. For every standard Borel
parameter space $Z$ and Borel $B\subseteq Z\times K$, the condition
that $\{n\in N:(z,xn^{-1})\in B\}$ is meager is Borel in $(z,x)$
by the category quantifier. This is the parameter-dependent definition
of idealistic in the authors' Corrections note to {cite}`KechrisMacdonald2016`.
Thus (Lemma 3.8, p. 191, with the authors' Corrections of {cite}`KechrisMacdonald2016`)
applies. The $F$-saturation $Y_0$ of $f(K)$ is a $Q$-invariant Borel
subset of $Y$, and $E_N^K$ is classwise Borel isomorphic, and hence
Borel bireducible, with $F\mathbin{\upharpoonright}Y_0$. This
restriction is the orbit relation of the Borel action of $Q$ on $Y_0$.
By the Becker–Kechris theorem (Theorem 4.4.6 of {cite}`Gao2009`),
$Y_0$ carries a Polish topology, with the same Borel sets, for which
this action is continuous, and $Q$ is isomorphic to a closed subgroup
of $S_\infty$ (Theorem 2.4.1 of {cite}`Gao2009`). The change of
topology affects neither $F\mathbin{\upharpoonright}Y_0$ nor its
potential complexity classes.

If $N\in\boldsymbol{\Sigma}^0_3(K)$, continuity of
$(x,y)\mapsto x^{-1}y$ gives
$E_N^K\in\boldsymbol{\Sigma}^0_3(K\times K)$.
Potential pointclass membership is invariant under Borel
bireducibility. Hence $F\mathbin{\upharpoonright}Y_0$ is
potentially $\boldsymbol{\Sigma}^0_3$.
By Theorem 4.1(ii), p. 84 of {cite}`HKL1998`, it is potentially
$\boldsymbol{\Sigma}^0_2$; see also Theorem 12.5.7 of {cite}`Gao2009`.
The same holds for $E_N^K$, and {prf:ref}`thm-cc-polishable-complexity`(2)
therefore gives $N\in\boldsymbol{\Sigma}^0_2(K)$.
This proves {eq}`eq-cc-countable-structures-collapse`, in
particular when $K$ is any Solecki subgroup relative to $N$.

Write the Solecki rank of $N$ in $G$ as $\alpha=\lambda+n$.
Apply {prf:ref}`thm-cc-complexity` with $H=N$.
When $n\geq1$, put $S=s_{\lambda+n-1}^N(G)$.
Case (2b) is impossible: membership in
$D(\boldsymbol{\Pi}^0_2)(S)$ implies membership in
$\boldsymbol{\Sigma}^0_3(S)$, and
{eq}`eq-cc-countable-structures-collapse` then gives
$N\in\boldsymbol{\Sigma}^0_2(S)$, contrary to that case.

For case (2d), suppose that $n\geq2$ and that the
additive alternative holds. Put
$T=s_{\lambda+n-2}^N(G)$.
Since $N\in\boldsymbol{\Sigma}^0_{1+\lambda+n}(G)$,
{prf:ref}`cor-cc-relativize` gives
$N\in\boldsymbol{\Sigma}^0_3(T)$.
Equation {eq}`eq-cc-countable-structures-collapse` yields
$N\in\boldsymbol{\Sigma}^0_2(T)\subseteq\boldsymbol{\Pi}^0_3(T)$.
As $s_1^N(T)$ is the smallest Polish
$\boldsymbol{\Pi}^0_3$ subgroup of $T$ containing $N$, this implies

$$
 N=s_1^N(T)=s_{\lambda+n-1}^N(G),
$$

contradicting the rank $\lambda+n$.
The remaining alternatives in {prf:ref}`thm-cc-complexity`
are precisely those in {eq}`eq-cc-countable-structures-list`.

Finally, the realisation assertion of {prf:ref}`thm-cc-classification-nonarchimedean`, with its
proof in [](#sec-cc-existence), supplies a non-Archimedean Polish
subgroup of $\mathbb Z^\mathbb N$ for each listed class.
Every Borel action of a non-Archimedean Polish group has an
orbit relation classifiable by countable structures: up to
isomorphism the group is a closed subgroup of $S_\infty$
(Theorem 2.4.1 of {cite}`Gao2009`), its action extends to a
Borel $S_\infty$-action in which every orbit contains exactly one of
the original orbits (Theorem 2.3.5(a) of {cite}`BeckerKechris1996`),
and the logic action of a language with symbols of unbounded arity is
a universal Borel $S_\infty$-action
(Theorem 2.7.3 of {cite}`BeckerKechris1996`). Applying this to the
translation action proves the converse.
:::

Relative to {eq}`eq-cc-upper`, {prf:ref}`thm-cc-countable-structures`
excludes precisely the least indices

$$
 \sigma+\tfrac12-\varepsilon
 \quad(\sigma\text{ a countable successor}),\qquad
 \lambda+\tfrac12+\varepsilon
 \quad(\lambda\text{ zero or a countable limit}).
$$

The exclusion concerns exact complexity classes, not membership in
the corresponding cumulative pointclasses. The realisation assertion
shows that no further index in {eq}`eq-cc-countable-structures-list`
can be excluded under this hypothesis alone.

(sec-cc-sr)=
## The Saint Raymond rank

Saint Raymond introduced in Définition 18 of {cite}`SaintRaymond1976`
a notion of rank (therein called *degree*) for Fréchet
subspaces of Fréchet spaces; see [](#sec-cc-frechetable). We
consider in this section the natural generalisation of such a notion to
Polish subgroups of Polish groups. Recall that for a complexity class $\Gamma $, and a Polish subgroup $H$ of a Polish group $G$, we define $\Gamma (G)|_{H}$ to be the collection of sets of the form $A\cap H$ for $A\in \Gamma (G)$.

:::{prf:definition}
:label: def-cc-degree

Suppose that $G$ is a Polish group, and $H\subseteq
G$ is a Polish subgroup. The *Saint Raymond* *rank* of $H$ is
the least countable ordinal $\alpha $ such that every open subset in the
Polish group topology of $H$ belongs to $\boldsymbol{\Sigma }_{1+\alpha
}^{0}(G)|_{H}$.
:::

Suppose that $X,Y$ are Polish spaces, and $\alpha $ is a countable ordinal.
As in p. 216 of {cite}`SaintRaymond1976`, one can define $\mathcal{B
}_{\alpha }\left( X,Y\right) $ to be the set of Borel functions that have
class at most $\alpha$, meaning that they are $\boldsymbol{\Sigma }_{1+\alpha }^{0}$-measurable. This is Saint Raymond's indexing convention;
for infinite $\alpha$ it differs from the usual Baire-class indexing
in Definition 24.2 and Theorem 24.3 of {cite}`Kechris1995`, which uses
$\boldsymbol\Sigma^0_{\alpha+1}$-measurability.
By definition, the Saint Raymond rank of $H$
is the least countable ordinal $\alpha $ such that the identity function of $H$ belongs to $\mathcal{B}_{\alpha }\left( X,Y\right) $, where $X$ is equal
to $H$ endowed with the subspace topology inherited from $G$, and $Y$ is
equal to $H$ endowed with its Polish group topology. Adapting an argument of
Tsankov from {cite}`Tsankov2006`, we now show that the
Saint Raymond rank and the Solecki rank of a Polish subgroup of $G$
coincide.

:::{prf:theorem}
:label: thm-cc-saint-raymond-rank

Suppose that $G$ is a Polish group, and $H\subseteq G$ is a Polish
subgroup. Then the Saint Raymond rank is equal to the Solecki rank.
:::

For Fréchet subspaces, the underlying linear rank criterion
is due to Saint Raymond
(Corollaire 45 and Théorème 54 of {cite}`SaintRaymond1976`);
his canonical approximation is given in
Théorème 31 and Corollaire 53 of {cite}`SaintRaymond1976`.
The theorem extends this identification to arbitrary Polish subgroups.

:::{prf:proof}

By {prf:ref}`lem-cc-unrelativize` we have that the Saint Raymond rank is
less than or equal to the Solecki rank. We prove the converse inequality as
in the proof of Proposition 4.6 of {cite}`Tsankov2006`. If $H $ has Saint Raymond rank $\alpha $, then every open set in $H$ belongs to $\boldsymbol{\Sigma }_{1+\alpha }^{0}(G)|_{H}$. Suppose that $U$ is an open
neighbourhood of the identity in $H$, and let $V$ be an open neighbourhood of
the identity in $H$ such that $V^{-1}V\subseteq U$. Then there exists $A\in 
\boldsymbol{\Sigma }_{1+\alpha }^{0}(G)$ such that $A\cap H=V$. Thus, $1\in
A^{\Delta V}$, where $A^{\Delta V}\cap s_{\alpha }^{H}(G)$ is open in $s_{\alpha }^{H}(G)$ by {prf:ref}`lem-cc-relativize`. Furthermore, we have
that $A^{\Delta V}\cap H\subseteq V^{-1}V\subseteq U$. This shows that $U$
contains a neighbourhood of the identity with respect to the topology on $H$
induced by $s_{\alpha }^{H}(G)$. This shows that the Polish topology on $H$
is the subspace topology induced by $s_{\alpha }^{H}(G)$, whence $H$ is
closed in $s_{\alpha }^{H}(G)$. As $H$ is dense in $s_{\alpha }^{H}(G)$, we
have that $H=s_{\alpha }^{H}(G)$. This shows that $H$ has Solecki rank at
most $\alpha $.
:::
