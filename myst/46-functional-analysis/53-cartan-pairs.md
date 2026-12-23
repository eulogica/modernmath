(sec-cartan-pairs)=
# Cartan pairs

A Cartan subalgebra of a C*-algebra is a maximal abelian subalgebra whose normalisers generate
the algebra and onto which there is a faithful conditional expectation. The definition is
modelled on Cartan subalgebras of von Neumann algebras, which correspond to twisted measured
equivalence relations. Every Cartan subalgebra of a separable C*-algebra arises from a twist
over a topologically principal étale groupoid, the Weyl groupoid, which it determines up to
isomorphism ({prf:ref}`thm-renault-cartan`). Cartan pairs thus let one read dynamical invariants
of a groupoid, such as its cohomology ([](#sec-topological-groupoids)), off a C*-algebra and its
diagonal. [](#sec-dynamical-length-cartan-pairs) compares, in this way, the cohomological
lengths of the Weyl groupoid ([](#sec-cohomological-length-groupoids)) with the derivation and
automorphism lengths of the algebra ([](#sec-derivation-automorphism-length)). The second part
of this section treats the unitary normalisers of a maximal abelian subalgebra, metric
normality, local closure, and normaliser correction ([](#sec-cp-normaliser-correction)).

Groupoids, their unit space $G^{(0)}$, range and source maps $r$ and $s$, and the
notions of étale, effective, and topologically principal groupoids are as in
[](#sec-topological-groupoids). A *bisection* of an étale groupoid
is an open set on which $r$ and $s$ are injective. A groupoid is
*principal* if every isotropy group is trivial.

:::{prf:definition} Conditional expectation
:label: def-conditional-expectation

A *conditional expectation* of a C*-algebra $A$ onto a C*-subalgebra $B$ is
a projection of norm one of $A$ onto $B$. It is
*faithful* if $E(a^*a)=0$ implies $a=0$.
:::

:::{prf:definition} Twist
:label: def-twist

Let $G$ be a locally compact Hausdorff étale groupoid. A *twist* over $G$ is
a central groupoid extension

$$
\mathbb{T}\times G^{(0)}\longrightarrow\Sigma\longrightarrow G
$$

of topological groupoids, where $\mathbb{T}$ is the circle group; thus $\Sigma$ is
a principal $\mathbb{T}$-space with $\Sigma/\mathbb{T}=G$. The associated line
bundle $L=(\mathbb{C}\times\Sigma)/\mathbb{T}$ is a Fell bundle over $G$, and its
sections are the functions $f\colon\Sigma\to\mathbb{C}$ with
$f(z\sigma)=f(\sigma)z$ for $z\in\mathbb{T}$; twists over $G$ correspond to Fell
line bundles over $G$. The compactly supported continuous sections form a
$*$-algebra under convolution, whose completion for the reduced norm is the
*reduced C*-algebra* $C^*_{\mathrm{r}}(G;\Sigma)$ of the twist. For the trivial twist $\Sigma=\mathbb{T}\times G$
it is the reduced groupoid C*-algebra $C^*_{\mathrm{r}}(G)$. If $G$ is second
countable, restriction of sections to the unit space extends to a faithful
conditional expectation of $C^*_{\mathrm{r}}(G;\Sigma)$ onto $C_0(G^{(0)})$, which
is the only one if $G$ is topologically principal.
:::

:::{prf:definition} Normaliser
:label: def-normaliser

Let $B$ be a C*-subalgebra of a C*-algebra $A$. Its *normaliser* is

$$
N(B)=\{n\in A:nBn^*\subseteq B\ \text{and}\ n^*Bn\subseteq B\},
$$

and $B$ is *regular* if $N(B)$ generates $A$ as a C*-algebra.
:::

:::{prf:definition} Cartan subalgebra
:label: def-cartan-subalgebra

An abelian C*-subalgebra $B$ of a C*-algebra $A$ is a *Cartan subalgebra* if

1. $B$ contains an approximate unit of $A$;
2. $B$ is maximal abelian;
3. $B$ is regular;
4. there is a faithful conditional expectation of $A$ onto $B$. The pair $(A,B)$ is then a *Cartan pair*.
When $A$ is unital, condition (1) says that $B$ contains the unit of $A$.
:::

:::{prf:definition} Weyl groupoid and Weyl twist
:label: def-weyl-groupoid

Let $B$ be an abelian C*-subalgebra of a C*-algebra $A$ that contains an
approximate unit of $A$, and write $B=C_0(X)$. For $n\in N(B)$ the open sets
$\operatorname{dom}(n)=\{x\in X:n^*n(x)>0\}$ and
$\operatorname{ran}(n)=\{x\in X:nn^*(x)>0\}$ carry a unique homeomorphism
$\alpha_n\colon\operatorname{dom}(n)\to\operatorname{ran}(n)$ with
$n^*bn(x)=b(\alpha_n(x))\,n^*n(x)$ for all $b\in B$ and $x\in\operatorname{dom}(n)$. These homeomorphisms form a pseudogroup on
$X$, the *Weyl pseudogroup*, and the *Weyl groupoid* $G(B)$ is its
groupoid of germs. The *Weyl twist*
$\Sigma(B)$ is the groupoid of classes $[x,n,y]$ of triples with $n\in N(B)$,
$n^*n(y)>0$, and $x=\alpha_n(y)$, where $(x,n,y)\sim(x',n',y')$ if $y=y'$ and
$nb=n'b'$ for some $b,b'\in B$ with $b(y),b'(y)>0$; if $B$ is maximal abelian,
$\mathbb{T}\times X\to\Sigma(B)\to G(B)$ is an extension.
:::

:::{prf:theorem} Cartan subalgebras and twisted groupoids
:label: thm-renault-cartan

Let $\Sigma$ be a twist over a second countable, locally compact Hausdorff,
topologically principal étale groupoid $G$. Then $C_0(G^{(0)})$ is a Cartan
subalgebra of $C^*_{\mathrm{r}}(G;\Sigma)$.
Conversely, let $B$ be a Cartan subalgebra of a separable C*-algebra $A$. Then
there are a twist $\Sigma$ over a second countable, locally compact Hausdorff,
topologically principal étale groupoid $G$ and an isomorphism of
$C^*_{\mathrm{r}}(G;\Sigma)$ onto $A$ carrying $C_0(G^{(0)})$ onto $B$; the twist
is unique up to isomorphism, and it is isomorphic to the Weyl twist
$\Sigma(B)\to G(B)$. In particular the Weyl
groupoid of a Cartan pair is effective
({prf:ref}`prop-effective-topologically-principal`).
:::

:::{prf:proposition} Unique extension property and principal groupoids
:label: prop-cstar-diagonal

A Cartan subalgebra $B$ of $A$ has the *unique extension property* if every
pure state of $B$ extends uniquely to a state of $A$; a Cartan subalgebra with
this property is a *C*-diagonal*. A Cartan
subalgebra has the unique extension property if and only if its Weyl groupoid
is principal.
:::

:::{prf:example} Matrices
:label: ex-cartan-matrices

The subalgebra $D_n$ of diagonal matrices in $M_n$ is the basic example of a
maximal abelian subalgebra, and every maximal abelian subalgebra of $M_n$ is
conjugate to it by a unitary. It is a Cartan
subalgebra: it contains the unit, the matrix units $e_{ij}$ normalise it and
span $M_n$, and the map that replaces the off-diagonal entries of a matrix by
zero is a faithful conditional expectation onto $D_n$.
:::

:::{prf:example} Crossed products
:label: ex-cartan-crossed-products

Let a discrete group $\Gamma$ act on a commutative C*-algebra $B=C_0(X)$. Then $B$ is maximal abelian in the reduced crossed product
exactly when the action is *topologically free*, that is, when for every
$s\neq e$ the set of points of $X$ fixed by $s$ has empty interior; this amounts
to the transformation groupoid $\Gamma\times X$ being topologically principal,
and the groupoid is principal exactly when the action is free. Two-sided
Bernoulli shifts are topologically free actions that are not free, and give
Cartan subalgebras without the unique extension property; and the C*-algebra of
a minimal homeomorphism of the Cantor set may contain uncountably many Cartan
subalgebras, all C*-diagonals, no two of them conjugate.
:::

:::{prf:example} AF algebras
:label: ex-cartan-af

An AF algebra has privileged Cartan subalgebras, obtained by diagonalising one after the other the terms
of an increasing sequence of finite-dimensional subalgebras with dense union; their twist is trivial and their Weyl
groupoids are the AF equivalence relations. They are conjugate under an
automorphism of the ambient algebra, but an AF algebra may contain other Cartan
subalgebras, some without the unique extension property.
:::

(sec-cp-normaliser-correction)=
## Normalisers, metric normality, and normaliser correction

This subsection measures how a maximal abelian subalgebra sits among the
symmetries of the ambient algebra. Its unitary normalisers fall into sheets at
mutual distance $2$; the commutator with the subalgebra controls the distance to it
(metric normality); and an automorphism preserving a Cartan subalgebra that is
close to an inner automorphism is implemented by a unitary close to a unitary
normaliser (normaliser correction). These properties underlie the relative lengths
of [](#sec-relative-lengths-cartan-pairs).

:::{prf:definition} Relative symmetry groups
:label: def-cp-relative-groups

Let $A$ be a unital C*-algebra and $B$ a unital C*-subalgebra of $A$. Write $U(A)$ for
the unitary group of $A$, $\operatorname{Ad}(u)=u(\cdot)u^*$ for $u\in U(A)$, and give the
automorphism group $\operatorname{Aut}(A)$ both the point-norm topology and the
*uniform metric* $\|\alpha-\beta\|=\sup_{\|a\|\leq1}\|\alpha(a)-\beta(a)\|$. Put

$$
\begin{aligned}
N(A|B)=\{n\in A:n^*Bn\subseteq B,\ nBn^*\subseteq B\},\qquad
N_{\mathrm f}(A|B)=\{n\in N(A|B):n^2=0\},\\
U(A|B)=N(A|B)\cap U(A)=\{u\in U(A):uBu^*=B\},
\end{aligned}
$$

the *normalisers*, *free normalisers*, and *unitary normalisers* of
$B$, and

$$
\begin{aligned}
\operatorname{Aut}(A|B)=\{\alpha\in\operatorname{Aut}(A):\alpha(B)=B\},\qquad
\operatorname{Aut}^B(A)=\{\alpha\in\operatorname{Aut}(A):\alpha|_B=\mathrm{id}_B\},\\
\operatorname{Inn}(A)=\{\operatorname{Ad}(u):u\in U(A)\},\qquad
\operatorname{Inn}(A|B)=\operatorname{Inn}(A)\cap\operatorname{Aut}(A|B),\qquad
\operatorname{Inn}^B(A)=\{\operatorname{Ad}(u):u\in U(B)\},\\
\operatorname{Aut}(A\Vert B)=\operatorname{Inn}(A)\operatorname{Aut}(A|B).
\end{aligned}
$$

For the real Banach space $\operatorname{aut}(A)$ of bounded $*$-derivations of $A$ and
$\operatorname{ad}(k)=[k,\cdot\,]$, put

$$
\begin{aligned}
\operatorname{inn}(A)=\{\operatorname{ad}(k):k\in iA_{\mathrm{sa}}\},\qquad
\operatorname{aut}(A|B)=\{\delta\in\operatorname{aut}(A):\delta(B)\subseteq B\},\\
\operatorname{inn}(A|B)=\{\operatorname{ad}(k):k\in i(B'\cap A)_{\mathrm{sa}}\},\qquad
\operatorname{aut}(A\Vert B)=\operatorname{inn}(A)+\operatorname{aut}(A|B).
\end{aligned}
$$

Write $\operatorname{Ph}^1\operatorname{Aut}(A)$ for the closure of $\operatorname{Inn}(A)$
in $\operatorname{Aut}(A)$ for the uniform metric. When $B$ contains the centre $ZA$ of
$A$, the *Weyl group* of the inclusion is
$\mathcal W(A|B)=U(A|B)/U(B)$.
:::

Since $\operatorname{Inn}(A)$ is normal in $\operatorname{Aut}(A)$, the product
$\operatorname{Inn}(A)\operatorname{Aut}(A|B)$ is the subgroup generated by the two
groups. The group $\operatorname{Aut}(A|B)$ is closed in $\operatorname{Aut}(A)$ for the
point-norm topology, because $\alpha(B)\subseteq B$ and $\alpha^{-1}(B)\subseteq B$ pass
to limits of automorphisms together with their inverses; likewise $U(A|B)$ is closed
in $U(A)$. The kernel of $\operatorname{Ad}\colon U(A|B)\to\operatorname{Aut}(A|B)$ is
$U(ZA)$, and $\operatorname{Inn}(A|B)\cong U(A|B)/U(ZA)$ is a Polish subgroup of
$\operatorname{Aut}(A|B)$ when $A$ is separable. A commutative C*-algebra has no
nonzero bounded derivations, so for abelian $B$ one has
$\operatorname{aut}(A|B)=\{\delta\in\operatorname{aut}(A):\delta|_B=0\}$.

(sec-cp-normaliser-sheets)=
### Unitary normalisers of a maximal abelian subalgebra

Let $D$ be a masa of a unital C*-algebra $A$, and write $D=C(X)$. Every
$u\in U(A|D)$ induces the automorphism $\beta_u=\operatorname{Ad}(u)|_D$ of $D$, and
hence a homeomorphism $\varphi_u$ of $X$ with $\beta_u(d)=d\circ\varphi_u^{-1}$ for
$d\in D$. As $D$
is maximal abelian, the kernel of this action of $U(A|D)$ is $U(D)$.

:::{prf:lemma}
:label: lem-cp-normalizer-state

Let $A$ be a separable unital C*-algebra, let $D\subseteq A$ be a unital C*-subalgebra, let $\chi$ be a character of $D$,
and let $\omega$ be a state of $A$ extending $\chi$. Then

$$
\omega (da)=\omega (ad)=\chi (d)\omega (a)\qquad (d\in D,\ a\in A).
$$
:::

:::{prf:proof}
If $\chi(d)=0$, Cauchy–Schwarz gives

$$
|\omega(da)|^2\leq\omega(dd^{\ast})\omega(a^{\ast}a)
=|\chi(d)|^2\omega(a^{\ast}a)=0,
$$

and similarly $\omega(ad)=0$. Apply this to $d-\chi(d)1$.
:::

:::{prf:theorem}
:label: thm-cp-normalizer-gap

Let $A$ be a separable unital C*-algebra, let $D\subseteq A$ be a masa, and let $u\in U(A|D)\setminus U(D)$. There is a
character $\chi$ of $D$ such that

$$
\Vert u-d\Vert ^{2}\geq 1+|\chi (d)|^{2}\qquad (d\in D).
$$ (eq-cp-normalizer-gap)

Consequently

$$
\mathrm{dist}(u,D)\geq 1,\qquad \mathrm{dist}(u,ZA)\geq 1,\qquad \Vert
u-\lambda 1\Vert \geq \sqrt{1+|\lambda |^{2}},
$$

for $\lambda \in \mathbb{C}$, and in particular $\Vert u-1\Vert \geq \sqrt{2}$.
:::

:::{prf:proof}
Since $u\notin U(D)$ and $D$ is a masa, $\beta _{u}\neq \mathrm{id}_{D}$ and
hence $\varphi _{u}\neq \mathrm{id}_{X}$. Choose $x_{0}\in X$ with $y_{0}:=\varphi _{u}(x_{0})\neq x_{0}$, let $\chi$ be evaluation at $y_{0}$,
and extend $\chi$ to a state $\omega$ of $A$. Choose $d_{0}\in C(X)$ with $d_{0}(x_{0})=1$ and $d_{0}(y_{0})=0$. Since $ud_{0}=\beta _{u}(d_{0})u$,
{prf:ref}`lem-cp-normalizer-state` gives

$$
0=\chi (d_{0})\omega (u)=\omega (ud_{0})=\chi (\beta _{u}(d_{0}))\omega
(u)=\omega (u),
$$

because $\chi (\beta _{u}(d_{0}))=d_{0}(x_{0})=1$. Thus also $\omega
(u^{\ast })=0$, and for $d\in D$,

$$
\begin{aligned}
\omega ((u-d)^{\ast }(u-d))& =1-\chi (d)\omega (u^{\ast })-\overline{\chi (d)}\omega (u)+|\chi (d)|^{2} \\
& =1+|\chi (d)|^{2}.
\end{aligned}
$$

This proves {eq}`eq-cp-normalizer-gap`. Because $D$ is a masa, $ZA\subseteq
D$, and all the stated consequences follow.
:::

:::{prf:lemma}
:label: lem-cp-normalizer-zero-two

If $X$ is compact Hausdorff and $\beta \in
\mathrm{Aut}(C(X))$, then $\Vert \beta -\mathrm{id}\Vert \in \{0,2\}$.
:::

:::{prf:proof}
Only the nontrivial case needs proof. Write $\beta (f)=f\circ \varphi ^{-1}$
with $\varphi \neq \mathrm{id}_{X}$, and choose $x_{0}$ with $y_{0}=\varphi
(x_{0})\neq x_{0}$. Urysohn's lemma gives $f\in C(X)$ with $\Vert f\Vert
\leq 1$, $f(x_{0})=1$, and $f(y_{0})=-1$. Then $|\beta
(f)(y_{0})-f(y_{0})|=2$.
:::

:::{prf:remark}
:label: rem-cp-zero-two-kadison-ringrose

The zero–two law is also a consequence of {prf:ref}`thm-kadison-ringrose-log`: if
$\Vert\beta-\mathrm{id}\Vert<2$, then $\beta$ is the exponential of a bounded derivation of $C(X)$, and
such a derivation is zero.
:::

:::{prf:corollary}
:label: cor-cp-normalizer-sheets

Let $A$ be a separable unital C*-algebra, and
let $D\subseteq A$ be a masa. Equip $U(A)/U(D)$ with the quotient metric
$\delta([u],[v])=\inf_{d\in U(D)}\Vert u-vd\Vert$, and write
$\varphi_u$ for the homeomorphism of $X=\widehat D$ with
$udu^*=d\circ\varphi_u^{-1}$ $(d\in D)$, for $u\in U(A|D)$.

- (a) The subgroup $U(D)$ is clopen in $U(A|D)$, and

  $$
  \{u\in U(A|D):\Vert u-1\Vert <\sqrt{2}\}\subseteq U(D).
  $$

  Distinct $U(D)$-cosets have quotient-metric distance at least $\sqrt{2}$.
- (b) The Weyl group $\mathcal{W}(A|D)$ is countable discrete
  and acts faithfully on $X=\widehat{D}$ through $[u]\mapsto \varphi _{u}$.
- (c) If $u,v\in U(A|D)$ lie in distinct $U(D)$-cosets, then

  $$
  \Vert \mathrm{Ad}(u)-\mathrm{Ad}(v)\Vert =2.
  $$

  For $[w]\in \mathcal{W}(A|D)$ define the corresponding sheet

  $$
  \Sigma _{\lbrack w]}:=\{\mathrm{Ad}(wg):g\in U(D)\}.
  $$

  Then $\{\mathrm{Ad}(u):u\in U(A|D)\}$ is the disjoint union of these sheets,
  and distinct sheets are pairwise at distance $2$.
- (d) A subset $S$ of $\{\mathrm{Ad}(u):u\in U(A|D)\}$ is
  uniformly closed if and only if its intersection with every sheet $\Sigma
  _{\lbrack w]}$ is uniformly closed.
- (e) The set $\{\mathrm{Ad}(u):u\in U(A|D)\}$ is uniformly closed if
  and only if $\{\mathrm{Ad}(g):g\in U(D)\}$ is uniformly closed.
- (f) For $0<\varepsilon <1$,

  $$
  \begin{aligned}
  & \{\mathrm{Ad}(u):u\in U(A|D),\ \mathrm{dist}(u,ZA)\leq \varepsilon \} \\
  & \qquad =\{\mathrm{Ad}(u):u\in U(D),\ \mathrm{dist}(u,ZA)\leq \varepsilon
  \}.
  \end{aligned}
  $$
:::

:::{prf:proof}
Part (a) follows by applying {prf:ref}`thm-cp-normalizer-gap` to $v^{\ast }u$; an open subgroup is also closed. The kernel computation above gives
faithfulness in (b), and discreteness follows from (a). If $A$ is separable,
then $U(A|D)$ is separable, so its discrete quotient is countable.

For (c), two-sided invariance reduces the assertion to $v=1$. If $u\notin
U(D)$, then $\beta _{u}\neq \mathrm{id}_{D}$, and {prf:ref}`lem-cp-normalizer-zero-two` gives

$$
\Vert \mathrm{Ad}(u)-\mathrm{id}\Vert \geq \Vert \beta _{u}-\mathrm{id}_{D}\Vert =2.
$$

The reverse inequality is automatic. For (d), a convergent sequence is
eventually contained in one sheet because distinct sheets are $2$-separated,
and left translation by $\mathrm{Ad}(w)$ is an isometry from the identity
sheet onto $\Sigma _{\lbrack w]}$. This also proves (e): every sheet is a
translate of the identity sheet and the sheets are uniformly separated.
Finally, if the distance of $u\in U(A|D)$ from $ZA$ is less than $1$, then
its distance from $D$ is less than $1$, so {prf:ref}`thm-cp-normalizer-gap`
gives $u\in U(D)$.
:::

:::{prf:remark}
:label: rem-cp-normalizer-relations

The homeomorphism $\varphi_u$
attached to a unitary normaliser $u$ is the partial homeomorphism
$\alpha_u$
of {prf:ref}`def-weyl-groupoid`. That $\varphi_u$ is the identity only for $u\in D$, as $D$ is a masa, is the qualitative background for
the action used above and for part (b); it does not give the
norm estimate {eq}`eq-cp-normalizer-gap` or the sharp separation constants in
parts (a) and (c).
:::

:::{prf:remark}
:label: rem-cp-normaliser-von-neumann

There is also a von Neumann-algebraic analogue of the above results. For a
faithful normal conditional expectation $E\colon M\rightarrow N$ of von Neumann algebras, the connected components of the normaliser of $E$ in the unitary group of $M$ form a discrete group, the Weyl group of $E$.
:::

:::{prf:remark}
:label: rem-cp-normaliser-finite-factors

{prf:ref}`thm-cp-normalizer-gap` can be compared with analogous results in
the context of finite factors, in which case the operator norm is replaced
with the $2$-norm.
:::

(sec-cp-metric-normality)=
### Metric normality and the unique extension property

For a unital inclusion $B\subseteq A$ of C*-algebras and $a\in A$, put
$\mathcal D_B(a)=\overline{\operatorname{co}}\{vav^*:v\in U(B)\}$. When $B=A$ this is the
Dixmier set of $a$, and $A$ has the Dixmier property if $\mathcal D_A(a)$ meets the centre for
every $a$; Dixmier's approximation theorem gives it for von Neumann algebras. For a unital
abelian C*-subalgebra $B$, every pure state of $B$ extends uniquely to a state of $A$ if and
only if $\mathcal D_B(a)\cap B$ is nonempty for every $a\in A$. These conditions force $B$ to be
a masa: if $a\in B'\cap A$, then $\mathcal D_B(a)=\{a\}$, so $a\in B$. There is then a unique
conditional expectation $E$ of $A$ onto $B$, and $\{E(a)\}=\mathcal D_B(a)\cap B$ for every
$a\in A$.

:::{prf:definition}
:label: def-cp-uep

Let $A$ be a unital C*-algebra, and let $B\subseteq A$ be a
unital abelian C*-subalgebra. Then $B$ has the *unique extension property in $A$* if:

- (UEP) Every pure state of $B$ has a unique extension to a
  (necessarily pure) state of $A$.
:::

:::{prf:definition}
:label: def-cp-metric-normality

Let $A$ be a unital C*-algebra, let $B\subseteq A$ be a masa, and let $C>0$. We say that $B$ satisfies *metric normality with constant $C$* if

$$
\mathrm{dist}(a,B)\;\leq \;C\;\sup_{u\in U(B)}\Vert ua-au\Vert \qquad (a\in
A).
$$ (eq-cp-finite-metric-normality)

We say that $B$ satisfies *metric normality* if it satisfies metric
normality with constant $C$ for some $C>0$.
:::

:::{prf:proposition}
:label: prop-cp-metric-normality-closed-range

Let $A$ be a unital C*-algebra
and let $B\subseteq A$ be a masa. Then $\mathcal{B}^{1}(B,A)=\{\mathrm{ad}(a)|_{B}:a\in A\}$, and

$$
\Phi :A/B\longrightarrow \mathcal{Z}^{1}(B,A),\qquad \Phi \left( a+B\right) =\mathrm{ad}(a)|_{B}\text{,}
$$

is a well-defined injective bounded linear map of norm at most $2$, with
range $\mathcal{B}^{1}(B,A)$. Moreover, the following assertions are
equivalent:

1. $B$ satisfies metric normality;
2. $\Phi$ is bounded below;
3. $\mathcal{B}^{1}(B,A)$ is norm-closed in $\mathcal{Z}^{1}(B,A)$;
4. $H^{1}\left( B,A\right)$ is Hausdorff;
5. there is no bounded sequence $\left( a_{n}\right)$ in $A$ such that $\sup_{u\in U(B)}\Vert ua_{n}-a_{n}u\Vert \rightarrow 0$ and $\mathrm{dist}(a_{n},B)=1$ for every $n$.

When these hold, the least constant $C$ in {eq}`eq-cp-finite-metric-normality`
is the norm of the inverse of $\Phi$ on its range; it satisfies $C\geq 1/2$
whenever $B\neq A$, with equality for the diagonal masa in $M_{2}\left(
\mathbb{C}\right)$.
:::

:::{prf:proof}
Since $B$ is abelian, $\mathrm{ad}(a)|_{B}$ depends only on the coset $a+B$,
and it is a derivation of $B$ into $A$ because $\mathrm{ad}(a)$ is a
derivation of $A$. Conversely, an inner derivation of $B$ into $A$ is by
definition of the form $\mathrm{ad}(a)|_{B}$ with $a\in A$. Thus $\Phi$ is
well defined with range $\mathcal{B}^{1}(B,A)$.

Write $n\left( a\right) :=\sup_{u\in U(B)}\Vert ua-au\Vert$. By the
Russo–Dye theorem the closed unit ball of $B$ is the closed convex hull of $U(B)$, and $b\mapsto \Vert ab-ba\Vert$ is convex and continuous, so that

$$
\left\Vert \Phi \left( a+B\right) \right\Vert =\sup_{\Vert b\Vert \leq
1}\Vert ab-ba\Vert =n\left( a\right) \text{.}
$$

For $b\in B$ we have $n\left( a\right) =n\left( a-b\right) \leq 2\Vert
a-b\Vert$, whence $n\left( a\right) \leq 2\,\mathrm{dist}(a,B)=2\Vert
a+B\Vert$ and $\Vert \Phi \Vert \leq 2$. If $n\left( a\right) =0$, then $a$
commutes with every unitary of $B$ and hence with $B$, so that $a\in
B^{\prime }\cap A=B$ by maximal abelianness; thus $\Phi$ is injective.

By definition, {eq}`eq-cp-finite-metric-normality` holds with constant $C$ if
and only if $\Vert a+B\Vert \leq C\Vert \Phi \left( a+B\right) \Vert$ for
every $a\in A$, which is (2). Since $B$ is closed, $A/B$ is a Banach space,
and $\mathcal{Z}^{1}(B,A)$ is a Banach space; an injective bounded linear
map between Banach spaces is bounded below if and only if it has closed
range, so (2) and (3) are equivalent. Assertion (4) is a restatement of (3),
the quotient seminorm on $H^{1}\left( B,A\right)$ being a norm precisely
when $\mathcal{B}^{1}(B,A)$ is closed.

If (2) fails, choose $a_{n}\in A$ with $\Vert a_{n}+B\Vert =1$ and $n\left(
a_{n}\right) \rightarrow 0$; replacing $a_{n}$ by $a_{n}-b_{n}$ for suitable
$b_{n}\in B$ changes neither quantity and gives $\Vert a_{n}\Vert \leq 2$,
so (5) fails. Conversely, a sequence as in (5) witnesses that $\Phi$ is not
bounded below.

Finally, $n\leq 2\,\mathrm{dist}(\cdot ,B)$ forces $\mathrm{dist}(a,B)\leq
C\,n\left( a\right) \leq 2C\,\mathrm{dist}(a,B)$, so $C\geq 1/2$ as soon as $\mathrm{dist}(a,B)>0$ for some $a\in A$. For the diagonal masa $B$ in $M_{2}\left( \mathbb{C}\right)$ and $a$ with off-diagonal entries $x$ and $y$
one computes $\mathrm{dist}(a,B)=\max \{\left\vert x\right\vert ,\left\vert
y\right\vert \}$ and, taking $u=\mathrm{diag}(1,-1)$, $n\left( a\right)
=2\max \{\left\vert x\right\vert ,\left\vert y\right\vert \}$; hence $C=1/2$.
:::

:::{prf:corollary}
:label: cor-cp-metric-normality-skew

Let $A$ be a unital C*-algebra and let $B\subseteq A$ be a masa satisfying metric normality with constant $C$. Then
the bounded real-linear map

$$
S:iA_{\mathrm{sa}}\longrightarrow \mathcal{B}(B,A),\qquad S\left( k\right) =\mathrm{ad}\left( k\right) |_{B}\text{,}
$$

satisfies $\ker \left( S\right) =iB_{\mathrm{sa}}$ and

$$
\mathrm{dist}(k,iB_{\mathrm{sa}})=\mathrm{dist}(k,B)\leq C\sup_{u\in
U(B)}\Vert ku-uk\Vert =C\Vert S\left( k\right) \Vert \qquad (k\in iA_{\mathrm{sa}})\text{.}
$$ (eq-cp-metric-normality-skew-estimate)

In particular, $S$ induces a bounded-below map on $iA_{\mathrm{sa}}/iB_{\mathrm{sa}}$, and $\mathrm{ran}\left( S\right)$ is closed in $\mathcal{B}(B,A)$.
:::

:::{prf:proof}
By {prf:ref}`prop-cp-metric-normality-closed-range`, $\mathrm{ad}\left(
k\right) |_{B}=0$ if and only if $k\in B$, so that $\ker \left( S\right)
=iA_{\mathrm{sa}}\cap B=iB_{\mathrm{sa}}$, and $\Vert S\left( k\right) \Vert
=\sup_{u\in U(B)}\Vert ku-uk\Vert$. If $k\in iA_{\mathrm{sa}}$ and $b\in B$, then $\left( b-b^{\ast }\right) /2\in iB_{\mathrm{sa}}$ and

$$
\left\Vert k-\frac{b-b^{\ast }}{2}\right\Vert =\left\Vert \frac{(k-b)-(k-b)^{\ast }}{2}\right\Vert \leq \Vert k-b\Vert \text{,}
$$

whence $\mathrm{dist}(k,iB_{\mathrm{sa}})=\mathrm{dist}(k,B)$. Now {eq}`eq-cp-finite-metric-normality` gives {eq}`eq-cp-metric-normality-skew-estimate`. The induced map on $iA_{\mathrm{sa}}/iB_{\mathrm{sa}}$ is therefore bounded below, and hence has closed range.
:::

:::{prf:remark}
:label: rem-cp-metric-normality-johnson

The equivalence with (4) accounts in a uniform way for the sources of metric normality used
below. As $B$ is abelian, it is amenable, so $H^{1}\left( B,X\right) =0$ for every *dual* Banach
$B$-bimodule $X$. When $A$ is a von Neumann algebra this applies to $X=A$ and yields
$\mathcal{B}^{1}(B,A)=\mathcal{Z}^{1}(B,A)$, so that every masa in a von Neumann algebra
satisfies metric normality. For a general C*-algebra $A$, one can instead take for $X$ the
canonical dual $B$-bimodule $A^{\ast\ast}$. Thus every derivation $B\rightarrow A$ is of the
form $\mathrm{ad}\left( x\right) |_{B}$ for some $x\in A^{\ast\ast}$, and

$$
H^{1}\left( B,A\right) \cong \{x\in A^{\ast\ast}:[x,B]\subseteq A\}\bigl/\bigl(A+(B^{\prime }\cap A^{\ast\ast})\bigr)\text{.}
$$

Under this algebraic identification, give the displayed quotient the
quotient seminorm transported from $H^{1}\left( B,A\right)$. Metric
normality is precisely the assertion that this seminorm is a norm,
equivalently that the quotient is Hausdorff.
:::

:::{prf:lemma}
:label: lem-cp-uep-estimate

Suppose that $A$ is a unital C*-algebra and $B\subseteq A$ is a masa with the unique extension property. Then:

1. there is a conditional expectation $E:A\rightarrow B$ such that

   $$
   E(a)\in \overline{\mathrm{co}}^{\Vert \cdot \Vert }\{vav^{\ast }:v\in
   U(B)\}\qquad (a\in A),
   $$
2. $B$ satisfies metric normality with constant $1$.
:::

:::{prf:proof}
The averaging formula in (1) is recalled at the beginning of this subsection; it is given here without proof. Hence

$$
\mathrm{dist}(a,B)\leq \Vert a-E(a)\Vert \leq \sup_{v\in U(B)}\Vert
va-av\Vert
$$

where the second inequality follows by approximating $E(a)$ by convex
combinations of $vav^{\ast }$.
:::

:::{prf:theorem} Unitisations of dual C*-algebras
:label: thm-cp-compact-sum-uep

Let $\Lambda$ be a nonempty set and, for every $\alpha\in\Lambda$, let $H_{\alpha}$ be a nonzero Hilbert space. Put

$$
J=\bigoplus_{\alpha\in\Lambda}K(H_{\alpha}),\qquad A=\widetilde{J},
$$

where $K(H_{\alpha})$ denotes the algebra of compact operators on $H_{\alpha}$, the direct sum is the $c_{0}$-direct sum, and $\widetilde{J}$
denotes the unitisation. Then every masa $B\subseteq A$ has the unique
extension property. Consequently, every masa in $A$ satisfies metric
normality with constant $1$.
:::

:::{prf:proof}
If $J$ is unital, then $\Lambda$ is finite and every $H_{\alpha}$ is
finite-dimensional. Thus $A$ is a finite direct sum of matrix algebras
(possibly with an additional scalar summand, according to the unitisation
convention). Every masa in $A$ contains the centre and is consequently a
direct sum of diagonal masas in the matrix summands. The rank-one
compression argument below gives the unique extension property in this case.
We may therefore suppose that $J$ is nonunital.

Identify $K(H_{\alpha})$ with the corresponding summand ideal $J_{\alpha}$
of $J$, and let

$$
D_{\alpha}=B\cap J_{\alpha}.
$$

We claim that

$$
B=\widetilde{\bigoplus_{\alpha\in\Lambda}D_{\alpha}}.
$$ (eq-cp-compact-sum-masa-decomposition)

Indeed, write $b=\lambda 1+x\in B$, where $x=(x_{\alpha})_{\alpha\in\Lambda}\in J$. Since $x\in B$, for every $\alpha$ the element $x_{\alpha}$, viewed
as an element of the summand $J_{\alpha}$, commutes with $B$. Hence $x_{\alpha}\in B^{\prime}\cap A=B$, and therefore $x_{\alpha}\in D_{\alpha}$.
Since $x$ is the norm limit of its finite-coordinate truncations, {eq}`eq-cp-compact-sum-masa-decomposition` follows.

Each $D_{\alpha}$ is a masa in $K(H_{\alpha})$. In fact, if $y\in J_{\alpha}$
commutes with $D_{\alpha}$, then {eq}`eq-cp-compact-sum-masa-decomposition`
shows that $y$ commutes with $B$. Thus $y\in B^{\prime}\cap A=B$, and hence $y\in D_{\alpha}$.

By simultaneous diagonalization of commuting compact normal operators, for
every $\alpha$ there are an orthonormal basis $(\xi_{\alpha,i})_{i\in
I_{\alpha}}$ of $H_{\alpha}$ and corresponding rank-one projections $p_{\alpha,i}$ such that

$$
D_{\alpha} =\overline{\mathrm{span}}\{p_{\alpha,i}:i\in I_{\alpha}\} \cong
c_{0}(I_{\alpha}).
$$

Here maximal abelianness rules out both a nonzero common kernel and joint
eigenspaces of dimension greater than one. Consequently, with

$$
I=\{(\alpha,i):\alpha\in\Lambda,\ i\in I_{\alpha}\},
$$

we have $B\cong\widetilde{c_{0}(I)}$. The pure states of $B$ are therefore
the coordinate characters $\chi_{\alpha,i}$ and the character $\chi_{\infty}$
that annihilates $B\cap J$.

Fix $(\alpha,i)\in I$ and put $p=p_{\alpha,i}$. If a state $\varphi$ of $A$
extends $\chi_{\alpha,i}$, then $\varphi(p)=1$. The Cauchy–Schwarz
inequality gives

$$
\varphi(a)=\varphi(pap)\qquad(a\in A).
$$

Since $pAp=\mathbb{C}p$, this determines $\varphi$ uniquely; it is the
vector state associated with $\xi_{\alpha,i}$.

Finally, let $\varphi$ extend $\chi_{\infty}$. As $F$ ranges over the finite
subsets of $I$, the projections

$$
e_{F}=\sum_{(\alpha,i)\in F}p_{\alpha,i}
$$

form an approximate identity for $J$ and belong to $B\cap J$. Hence $\varphi(e_{F})=0$, and, for $x\in J$,

$$
\left\vert\varphi(e_{F}x)\right\vert^{2}
\leq\varphi(e_{F})\varphi(x^{\ast}x)=0.
$$

Since $e_{F}x\rightarrow x$ in norm, $\varphi$ annihilates $J$. Thus $\varphi$ is the quotient character $A\rightarrow A/J\cong\mathbb{C}$. This
proves the unique extension property. The final assertion follows from {prf:ref}`lem-cp-uep-estimate`(2).
:::

:::{prf:remark}
:label: rem-cp-metric-normality-sources

The unique extension property and the Cartan hypothesis both give metric
normality with constant $1$, by {prf:ref}`lem-cp-uep-estimate` and {prf:ref}`lem-cp-effective-distance-estimate` respectively. The previous remark gives
metric normality, with no control on the constant, whenever $A$ is a von
Neumann algebra; in that case the constant may be taken to be at most $1$.

A general structural characterisation of masas satisfying metric normality
with *some* finite constant appears to be open. In particular, no description is known of the unital C*-algebras in which *every* masa is metrically
normal. In the general
form of the definition the supremum
in {eq}`eq-cp-finite-metric-normality` is taken over the unitaries of the
relative commutant of $B$ in $A$, which is $B$ itself when $B$ is a masa.
Taking instead $B=ZA$, so that the distance is measured to
the centre and the supremum is taken over $U(A)$, one recovers the constant
of {prf:ref}`thm-somerset-orc`, which is finite if and only if the
primitive spectrum of $A$ has finite connecting order. {prf:ref}`thm-cp-compact-sum-uep`
gives a further infinite-dimensional class in which every masa is metrically
normal.
:::

(sec-cp-local-closure)=
### Local closure

A masa with the unique extension property detects whether the automorphism length of
the ambient algebra is at most $\tfrac32$, through the following property of the
inclusion.

:::{prf:definition}
:label: def-cp-local-closure

Let $A$ be a unital C*-algebra, and let $B\subseteq A$ be a unital C*-subalgebra. We say that $B$ satisfies the *local closure property in $A$* if:

- (LC) There is $\varepsilon >0$ such that

  $$
  \overline{\{\mathrm{Ad}(u):u\in U(B),\ \Vert u-1\Vert \leq \varepsilon \}}^{\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right) }\subseteq \mathrm{Inn}(A),
  $$

  where the closure is taken in $\mathrm{Ph}^{1}\mathrm{Aut}(A)$ with respect
  to the uniform topology.
:::

:::{prf:lemma}
:label: lem-cp-rectify

Let $D\subseteq A$ be a C*-subalgebra with $1\in D$, let
$c\in U(A)$, and let $0<t\leq 1/8$. If $\mathrm{dist}(c,D)<t$, then there is $d\in U(D)$ with $\Vert c-d\Vert \leq 4t$.
:::

:::{prf:proof}
Choose $x\in D$ with $\Vert c-x\Vert <t$; then $\Vert x\Vert <1+t$. Hence

$$
\Vert x^{\ast }x-1\Vert =\Vert x^{\ast }x-x^{\ast }c+x^{\ast }c-c^{\ast
}c\Vert \leq \Vert x\Vert \,t+t<(2+t)t=:s,
$$

and symmetrically $\Vert xx^{\ast }-1\Vert <s$. Since $t\leq 1/8$ we have $s\leq \tfrac{17}{64}<1$, so $x^{\ast }x$ and $xx^{\ast }$ are invertible,
hence $x$ is invertible, and $\sigma (x^{\ast }x)\subseteq \lbrack 1-s,1+s]$. By spectral permanence, $x$ is invertible in $D$ and $d:=x(x^{\ast
}x)^{-1/2}\in D$; one checks $d^{\ast }d=1$ and, using invertibility of $x$,
$dd^{\ast }=x(x^{\ast }x)^{-1}x^{\ast }=1$, so $d\in U(D)$. Writing $x=d\,(x^{\ast }x)^{1/2}$,

$$
\Vert x-d\Vert =\bigl\Vert(x^{\ast }x)^{1/2}-1\bigr\Vert\leq \max \Bigl(1-\sqrt{1-s},\ \sqrt{1+s}-1\Bigr)\leq s,
$$

using $1-\sqrt{1-s}\leq s$ and $\sqrt{1+s}-1\leq s/2$ for $s\in \lbrack 0,1]$. Therefore $\Vert c-d\Vert \leq t+s=(3+t)t\leq 4t$.
:::

:::{prf:theorem}
:label: thm-cp-local-closure-characterization

Suppose that $A$ is a separable
unital C*-algebra and that $D\subseteq A$ is a masa with the unique
extension property in $A$. The following are equivalent:

1. $D$ satisfies (LC);
2. there is $\eta >0$ such that the closure

   $$
   \overline{\{\mathrm{Ad}(v):v\in U(A),\ \Vert v-1\Vert\leq\eta\}}^{\mathrm{Ph}^{1}\mathrm{Aut}(A)}
   $$

   in $\mathrm{Ph}^{1}\mathrm{Aut}(A)$ is contained in $\mathrm{Inn}(A)$;
3. $\mathrm{Inn}\left( A\right)$ is $\boldsymbol{\Sigma }_{2}^{0}$ in $\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right)$, with respect to the uniform
   topology;
4. $A$ has automorphism length at most $3/2$.

Moreover, if $\varepsilon$ witnesses (LC), then one may take $\eta
=\varepsilon /3$ in (2).
:::

:::{prf:proof}
(1)$\Rightarrow$(2). This is the only implication that uses the inclusion. Its input from the
unique extension property is the Archbold–Bunce–Gregson averaging theorem, through the estimate with constant
one of {prf:ref}`lem-cp-uep-estimate`.

Let $\varepsilon$ witness (LC), put $\eta :=\varepsilon /3$, and
let $v_{j}\in U(A)$ satisfy $\Vert v_{j}-1\Vert \leq \eta$ and $\mathrm{Ad}(v_{j})\rightarrow \beta$ in norm; in particular $(\mathrm{Ad}(v_{j}))_{j}$
is Cauchy. Write $c_{jk}:=v_{j}^{\ast }v_{k}\in U(A)$ and

$$
s_{jk}:=\Vert \mathrm{Ad}(v_{j})-\mathrm{Ad}(v_{k})\Vert =\Vert \mathrm{Ad}(c_{jk})-\mathrm{id}\Vert =\sup_{\Vert a\Vert \leq 1}\Vert
c_{jk}\,a\,c_{jk}^{\ast }-a\Vert =\sup_{\Vert a\Vert \leq 1}\Vert \lbrack
c_{jk},a]\Vert ,
$$

using bi-invariance of the uniform metric and right multiplication by the
unitary $c_{jk}$. Since every $u\in U(D)$ has norm one,

$$
\sup_{u\in U(D)}\Vert \lbrack c_{jk},u]\Vert \;\leq \;s_{jk},
$$

so {prf:ref}`lem-cp-uep-estimate`(2) gives $\mathrm{dist}(c_{jk},D)\leq s_{jk}$.

Since $s_{jk}\rightarrow 0$, apply {prf:ref}`lem-cp-rectify` with $t=2s_{jk}$
for all large $j,k$ with $0<s_{jk}\leq1/16$. This gives a unitary $d_{jk}\in
U(D)$ such that $\Vert c_{jk}-d_{jk}\Vert \leq 8s_{jk}$. If $s_{jk}=0$, then
$c_{jk}$ commutes with $A$ and hence belongs to $ZA\subseteq D$, so we
take $d_{jk}=c_{jk}$. Therefore

$$
\delta ([v_{k}],[v_{j}])\;\leq \;\Vert v_{k}-v_{j}d_{jk}\Vert \;=\;\Vert
v_{j}^{\ast }v_{k}-d_{jk}\Vert \;\leq \;8s_{jk}\;\longrightarrow \;0.
$$

The quotient metric on $U\left( A\right) /U\left( D\right)$ is complete,
being the quotient of a complete bi-invariant metric by a closed subgroup. Therefore $[v_{k}]\rightarrow
\lbrack v]$ for some $v\in U(A)$; choosing near-optimal coset
representatives we obtain $e_{k}\in U(D)$ with

$$
\Vert v_{k}e_{k}-v\Vert \;\longrightarrow \;0.
$$

By continuity of $u\mapsto \mathrm{Ad}(u)$ and of inversion for the uniform
metric, $\mathrm{Ad}(v_{k}e_{k})\rightarrow \mathrm{Ad}(v)$ and $(\mathrm{Ad}(v_{k}))^{-1}\rightarrow \beta ^{-1}$, hence

$$
\mathrm{Ad}(e_{k})\;=\;(\mathrm{Ad}(v_{k}))^{-1}\circ \mathrm{Ad}(v_{k}e_{k})\;\longrightarrow \;\beta ^{-1}\circ \mathrm{Ad}(v)\;=:\;\gamma .
$$

For all $k,l$,

$$
\Vert e_{k}-e_{l}\Vert \;\leq \;\Vert v_{k}e_{k}-v\Vert +\Vert
v_{k}-v_{l}\Vert +\Vert v-v_{l}e_{l}\Vert \;\leq \;\Vert v_{k}e_{k}-v\Vert
+\Vert v_{l}e_{l}-v\Vert +2\eta ,
$$

where we used $\Vert v_{k}^{\ast }v-v_{l}^{\ast }v\Vert =\Vert
v_{k}-v_{l}\Vert \leq \Vert v_{k}-1\Vert +\Vert 1-v_{l}\Vert \leq 2\eta$.
Fix $N$ with $\Vert v_{j}e_{j}-v\Vert \leq \varepsilon /6$ for all $j\geq N$; then for $k\geq N$,

$$
\Vert e_{k}e_{N}^{\ast }-1\Vert \;=\;\Vert e_{k}-e_{N}\Vert \;\leq \;\tfrac{\varepsilon }{6}+\tfrac{\varepsilon }{6}+\tfrac{2\varepsilon }{3}\;=\;\varepsilon .
$$

The unitaries $f_{k}:=e_{k}e_{N}^{\ast }$ ($k\geq N$) lie in $U(D)$ and
satisfy $\Vert f_{k}-1\Vert \leq \varepsilon$, and

$$
\mathrm{Ad}(f_{k})\;=\;\mathrm{Ad}(e_{k})\circ (\mathrm{Ad}(e_{N}))^{-1}\;\longrightarrow \gamma \circ (\mathrm{Ad}(e_{N}))^{-1}.
$$

By (LC), $\gamma \circ (\mathrm{Ad}(e_{N}))^{-1}=\mathrm{Ad}(w)$
for some $w\in U(A)$. Hence $\gamma =\mathrm{Ad}(we_{N})$ and

$$
\beta \;=\;\mathrm{Ad}(v)\circ \gamma ^{-1}\;=\;\mathrm{Ad}(v\,e_{N}^{\ast
}\,w^{\ast })\;\in \;\mathrm{Inn}(A).
$$

(2)$\Rightarrow$(1). If $u\in U(D)$ and $\Vert u-1\Vert\leq\eta$, then $\mathrm{Ad}(u)$ belongs to the set whose closure occurs in (2). Therefore
(2), with $\varepsilon=\eta$, implies (LC).

(2)$\Leftrightarrow$(3). We use the standard Baire-category criterion for a
dense Polish subgroup $N$ of a Polish group $H$: $N$ is $\boldsymbol{\Sigma }_{2}^{0}$ in $H$ if and only if some intrinsic identity neighbourhood has $H$-closure contained in $N$. Indeed, the forward implication follows by
writing $N$ as a countable union of $H$-closed sets and applying the Baire
category theorem, while the converse follows by covering $N$ with countably
many translates of that closure. Apply the criterion to $N=\mathrm{Inn}(A)$
and $H=\mathrm{Ph}^{1}\mathrm{Aut}(A)$. The images of the norm balls about $1$ in $U(A)$ form an identity-neighbourhood basis for the quotient Polish
topology of $\mathrm{Inn}(A)$, so the criterion is exactly (2).

(3)$\Leftrightarrow$(4). This follows from the fact that

$$
\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right) =s_{1}^{\mathrm{Inn}(A)}(\mathrm{Aut}(A))
$$

and

$$
\mathrm{Ph}^{1}\mathrm{Out}\left( A\right) =\frac{\mathrm{Ph}^{1}\mathrm{Aut}\left( A\right) }{\mathrm{Inn}\left( A\right) }\text{;}
$$

see {prf:ref}`lem-dal-phantom-automorphism-1`.
:::

:::{prf:remark}
:label: rem-cp-local-closure-intrinsic

Conditions (2), (3), and (4) in {prf:ref}`thm-cp-local-closure-characterization` are intrinsic to $A$. Consequently,
among masas with the unique extension property, the local closure property
does not depend on the choice of the masa.
:::

(sec-cp-invariant-expectations)=
### Regular masas and invariant expectations

A masa $B$ of a unital C*-algebra $A$ is regular in the sense of
{prf:ref}`def-normaliser` exactly when $N(A|B)$ has dense linear span in $A$, since
$N(A|B)$ is a $*$-semigroup that contains $B$.

:::{prf:definition}
:label: def-cp-invariant-expectation

Let $A$ be a unital C*-algebra and let $B\subseteq A$ be a masa. A conditional expectation $E:A\rightarrow B$ is
said to be *invariant* if

$$
E(xax^{\ast })=xE(a)x^{\ast }\qquad (a\in A,\ x\in N(A|B)).
$$ (eq-cp-invariant-expectation)
:::

:::{prf:remark}
:label: rem-cp-invariant-expectation-literature

If $\mathcal{S}\subseteq N(A|B)$ is a
generating $\ast$-semigroup, a conditional expectation satisfying {eq}`eq-cp-invariant-expectation` for every $x\in \mathcal{S}$ is called an $\mathcal{S}$-invariant conditional expectation; when $\mathcal{S}=N(A|B)$,
it is called simply an invariant conditional expectation. The covariance identity is also expressed
by saying that the expectation is *normalised by a
normaliser*, or by a family of normalisers. For unitary normalisers, the same
identity also defines the normaliser of a conditional expectation.
:::

:::{prf:lemma}
:label: lem-cp-regular-expected-invariant

Let $A$ be a unital C*-algebra and
let $B\subseteq A$ be a regular masa. If $B$ is the range of a conditional
expectation $E:A\rightarrow B$, then $E$ is the unique conditional
expectation from $A$ onto $B$ and is invariant.
:::

:::{prf:proof}
A pseudo-expectation is a unital completely positive map from $A$ to the injective envelope of $B$ that is the
identity on $B$. As $B$ is a regular masa, there is exactly one pseudo-expectation; a conditional expectation
onto $B$ is a pseudo-expectation, so $E$ is unique. The pseudo-expectation is covariant for the partial
automorphisms given by the normalisers, and when the pseudo-expectation is an honest conditional expectation
onto $B$, this covariance becomes $E(v^{\ast }xv)=v^{\ast }E(x)v$ for $v\in N(A|B)$, which is
{eq}`eq-cp-invariant-expectation` for $v^{\ast}$. The uniqueness and the covariance of the
pseudo-expectation are given here without proof.
:::

Regularity alone does not give a conditional expectation, so it does not give an invariant one;
but by {prf:ref}`lem-cp-regular-expected-invariant` a conditional expectation onto a regular
masa is unique and invariant. In particular the faithful conditional expectation onto a Cartan
subalgebra ({prf:ref}`def-cartan-subalgebra`) is unique and invariant; in the Weyl groupoid
model it is restriction to the unit space. There are also regular masas with a conditional
expectation that is not faithful.

The next definition of a C*-diagonal uses free normalisers.

:::{prf:definition}
:label: def-cp-kumjian-diagonal

Let $A$ be a unital C*-algebra and $D\subseteq A$ a
unital abelian C*-subalgebra. The subalgebra $D$ is a *C*-diagonal* in $A$ if:

1. it is a masa;
2. there exists a faithful conditional expectation $E:A\rightarrow D$;
3. $D+\mathrm{span}\,N_{\mathrm{f}}(A|D)$ is dense in $A$.
:::

:::{prf:remark}
:label: rem-cp-kumjian-terminology

A normaliser $n\in N(A|D)$ is free exactly when $(n^{\ast}n)(nn^{\ast})=0$. This means that the
domain and the range of the partial homeomorphism $\alpha_n$ of {prf:ref}`def-weyl-groupoid` are
disjoint. Indeed, $n$ is the limit of $n(n^{\ast}n)^{1/k}$ and of $(nn^{\ast})^{1/k}n$ for
$k\to\infty$.
:::

By {prf:ref}`prop-cstar-diagonal`, a Cartan subalgebra of a separable unital
C*-algebra satisfies {prf:ref}`def-cp-kumjian-diagonal` if and only if it has the
unique extension property.

(sec-cp-normaliser-correction-property)=
### Normaliser correction

:::{prf:definition}
:label: def-cp-normalizer-correction

Let $A$ be a unital C*-algebra, and let $B\subseteq A$ be a unital C*-subalgebra. We say that $B$ has the *normaliser-correction property in $A$* if:

- (NC) For every $\varepsilon >0$ there is $\delta >0$ such that,
  whenever $u\in U(A)$ and $\beta \in \mathrm{Aut}(A|B)$ satisfy

  $$
  \Vert \mathrm{Ad}(u)\circ \beta -\mathrm{id}_{A}\Vert <\delta ,
  $$

  there is $w\in U(A|B)$ such that $\Vert u-w\Vert <\varepsilon$.
:::

:::{prf:theorem}
:label: thm-cp-nc-characterization

Let $A$ be a separable unital C*-algebra and
let $B\subseteq A$ be a unital C*-subalgebra. Then the following are
equivalent:

1. $B$ satisfies the normaliser-correction property (NC);
2. $\mathrm{Aut}(A\Vert B)=\langle \mathrm{Inn}(A),\mathrm{Aut}(A|B)\rangle$ is closed in $\mathrm{Aut}(A)$ for the uniform topology.
:::

:::{prf:proof}
(1)$\Rightarrow$(2). We first record the local factorisation furnished by
(NC). Given $\varepsilon >0$, choose a corresponding $\delta >0$.
If $\gamma \in \mathrm{Aut}(A\Vert B)$ and $\Vert \gamma -\mathrm{id}_{A}\Vert <\delta$, write $\gamma =\mathrm{Ad}(u)\circ \beta$ with $u\in
U(A)$ and $\beta \in \mathrm{Aut}(A|B)$. Choose $n\in U(A|B)$ with $\Vert
u-n\Vert <\varepsilon$ and put

$$
v:=un^{\ast },\qquad \sigma :=\mathrm{Ad}(n)\circ \beta .
$$

Then $\sigma \in \mathrm{Aut}(A|B)$, $\gamma =\mathrm{Ad}(v)\circ \sigma$,
and $\Vert v-1\Vert =\Vert u-n\Vert <\varepsilon$.

Let $(\alpha _{j})$ be a sequence in $\mathrm{Aut}(A\Vert B)$ such that $\Vert \alpha _{j}-\alpha \Vert \rightarrow 0$ for some $\alpha \in \mathrm{Aut}(A)$. It suffices to prove that $\alpha \in \mathrm{Aut}(A\Vert B)$.

For each $k\geq 1$, apply this factorisation with $\varepsilon _{k}=2^{-k}$,
and let $\delta _{k}>0$ be the resulting tolerance. Pass to a subsequence,
relabeled $(\alpha _{k})$, such that

$$
\Vert \alpha _{k}^{-1}\alpha _{k+1}-\mathrm{id}_{A}\Vert =\Vert \alpha
_{k+1}-\alpha _{k}\Vert <\delta _{k}.
$$ (eq-cp-fast-subsequence)

This is possible because the original sequence is norm Cauchy. Since $\mathrm{Aut}(A\Vert B)$ is a group, each right increment

$$
\gamma _{k}:=\alpha _{k}^{-1}\alpha _{k+1}
$$

belongs to $\mathrm{Aut}(A\Vert B)$. The factorisation above and {eq}`eq-cp-fast-subsequence` give

$$
\gamma _{k}=\mathrm{Ad}(v_{k})\circ \sigma _{k},\qquad \sigma _{k}\in
\mathrm{Aut}(A|B),\qquad \Vert v_{k}-1\Vert <2^{-k}.
$$

Write $\alpha _{1}=\mathrm{Ad}(w_{1})\circ \rho _{1}$, where $w_{1}\in U(A)$
and $\rho _{1}\in\mathrm{Aut}(A|B)$. Inductively define

$$
w_{k+1}:=\alpha _{k}(v_{k})w_{k},\qquad \rho _{k+1}:=\rho _{k}\sigma _{k}.
$$

We claim that

$$
\alpha _{k}=\mathrm{Ad}(w_{k})\circ \rho _{k}\qquad (k\geq 1).
$$ (eq-cp-alpha-factorization)

The assertion is true at $k=1$. If it holds at $k$, then

$$
\begin{aligned}
\alpha _{k+1}& =\alpha _{k}\circ \gamma _{k} \\
& =\alpha _{k}\circ \mathrm{Ad}(v_{k})\circ \sigma _{k} \\
& =\mathrm{Ad}(\alpha _{k}(v_{k}))\circ \alpha _{k}\circ \sigma _{k} \\
& =\mathrm{Ad}(\alpha _{k}(v_{k})w_{k})\circ \rho _{k}\circ \sigma _{k} \\
& =\mathrm{Ad}(w_{k+1})\circ \rho _{k+1},
\end{aligned}
$$

which proves the induction.

Because every $\alpha _{k}$ is isometric,

$$
\begin{aligned}
\Vert w_{k+1}-w_{k}\Vert & =\Vert (\alpha _{k}(v_{k})-1)w_{k}\Vert \\
& =\Vert v_{k}-1\Vert <2^{-k}.
\end{aligned}
$$

Thus $(w_{k})$ is norm Cauchy. Let $w=\lim_{k}w_{k}$. The norm limit of
unitaries is unitary, so $w\in U(A)$.

By {eq}`eq-cp-alpha-factorization`,

$$
\rho _{k}=\mathrm{Ad}(w_{k}^{\ast })\circ \alpha _{k}.
$$

It follows that

$$
\rho _{k}\longrightarrow \rho :=\mathrm{Ad}(w^{\ast })\circ \alpha
$$

uniformly. We claim that $\mathrm{Aut}(A|B)$ is uniformly closed in $\mathrm{Aut}(A)$. Indeed, suppose that $(\beta _{j})$ is a sequence in $\mathrm{Aut}(A|B)$ converging uniformly to $\beta \in \mathrm{Aut}(A)$. For $b\in B$ one
has $\beta (b)=\lim_{j}\beta _{j}(b)\in B$, so $\beta (B)\subseteq B$; since
$\Vert \beta _{j}^{-1}-\beta ^{-1}\Vert =\Vert \beta _{j}-\beta \Vert
\rightarrow 0$ by bi-invariance of the uniform metric, the same argument
gives $\beta ^{-1}(B)\subseteq B$, whence $\beta (B)=B$. This closedness
shows that $\rho \in \mathrm{Aut}(A|B)$. Therefore

$$
\alpha =\mathrm{Ad}(w)\circ \rho \in \mathrm{Aut}(A\Vert B),
$$

as required.

(2)$\Rightarrow$(1). Assume that $\mathrm{Aut}(A\Vert B)$ is uniformly
closed. Let $X:=\mathrm{Aut}(A\Vert B)/\mathrm{Aut}(A|B)$ be the space of
left cosets $\alpha \mathrm{Aut}(A|B)$. Let $d_{0}$ be the (two-sided
invariant) uniform metric on $\mathrm{Aut}\left( A\right)$. Since $\mathrm{Aut}(A|B)$ is closed,

$$
\bar{d}(\alpha \mathrm{Aut}(A|B),\gamma \mathrm{Aut}(A|B)):=\inf_{\beta \in
\mathrm{Aut}(A|B)}d_{0}(\alpha ,\gamma \beta )
$$

is a compatible complete metric on $X$. The map

$$
p:U(A)\longrightarrow X,\qquad p(u)=\mathrm{Ad}(u)\mathrm{Aut}(A|B),
$$

is continuous and onto by the product description of $\mathrm{Aut}(A\Vert B)$. Since $A$ is separable, $U(A)$ is separable, and hence $X$ is separable.
Thus $X$ is Polish.

The Polish group $U(A)$ acts continuously and transitively on $X$ by

$$
v\cdot (\alpha \mathrm{Aut}(A|B)):=(\mathrm{Ad}(v)\circ \alpha )\mathrm{Aut}(A|B).
$$

The Effros Open Mapping Theorem therefore shows that the orbit
map $p$ is open, its hypothesis being automatic here since the single orbit $X$ is Polish. Given $\varepsilon >0$, the set

$$
p(\{v\in U(A):\Vert v-1\Vert <\varepsilon \})
$$

is consequently a neighbourhood of $\mathrm{Aut}(A|B)$ in $X$. By continuity
of the quotient map $\mathrm{Aut}(A\Vert B)\rightarrow X$, there is $\delta >0$ such that every $\gamma \in \mathrm{Aut}(A\Vert B)$ with $\Vert \gamma -\mathrm{id}_{A}\Vert <\delta$ can be written

$$
\gamma =\mathrm{Ad}(v)\circ \sigma ,\qquad \Vert v-1\Vert <\varepsilon
,\quad \sigma \in \mathrm{Aut}(A|B).
$$

Now suppose that $u\in U(A)$ and $\beta \in \mathrm{Aut}(A|B)$ satisfy $\Vert \mathrm{Ad}(u)\circ \beta -\mathrm{id}_{A}\Vert <\delta$. Apply the
preceding factorisation to $\gamma =\mathrm{Ad}(u)\circ \beta$. Then

$$
\mathrm{Ad}(v^{\ast }u)=\sigma \circ \beta ^{-1}\in \mathrm{Aut}(A|B).
$$

Thus $w:=v^{\ast }u$ belongs to $U(A|B)$ and $\Vert u-w\Vert =\Vert
1-v^{\ast }\Vert <\varepsilon$. This concludes the proof that (NC) holds.
:::

:::{prf:proposition} Dimension-free finite-dimensional normaliser correction
:label: prop-cp-finite-dimensional-nc

Let $A$ be a unital C*-algebra and let $B\subseteq A$ be a unital finite-dimensional abelian C*-subalgebra. Then $B$
satisfies (NC). More precisely, if $0<\delta <1$, $u\in U(A)$, and $\beta \in\mathrm{Aut}(A|B)$ satisfy

$$
\Vert \mathrm{Ad}(u)\circ \beta -\mathrm{id}_{A}\Vert <\delta ,
$$

then there is $w\in U(A|B)$ such that $\Vert u-w\Vert <2\delta$.
:::

:::{prf:proof}
Put $\gamma :=\mathrm{Ad}(u)\circ \beta$, let $\mu$ be normalised Haar
measure on the compact group $U(B)$, and set

$$
x:=\int_{U(B)}\gamma (z)z^{\ast }\,d\mu (z).
$$

Since $\Vert \gamma (z)-z\Vert <\delta$ for $z\in U(B)$, one has $\Vert
x-1\Vert <\delta$. Moreover, invariance of Haar measure gives

$$
\gamma (y)xy^{\ast }=x\qquad (y\in U(B)),
$$

and hence $\gamma (b)x=xb$ for every $b\in B$. In particular, $x$ is
invertible, $x^{\ast }x\in B^{\prime }\cap A$, and the polar unitary $v:=x(x^{\ast }x)^{-1/2}$ satisfies

$$
\gamma (b)v=vb\qquad (b\in B).
$$

If $\eta :=\Vert x-1\Vert$, then the spectrum of $|x|$ is contained in $[1-\eta ,1+\eta ]$. Therefore

$$
\Vert v-x\Vert=\Vert 1-|x|\Vert\leq\eta, \qquad \Vert v-1\Vert \leq
2\eta<2\delta .
$$

Thus $vBv^{\ast }=\gamma (B)=uBu^{\ast }$, and $w:=v^{\ast }u$ belongs to $U(A|B)$ with $\Vert u-w\Vert =\Vert v-1\Vert <2\delta$.
:::

:::{prf:proposition}
:label: prop-cp-split-homogeneous-nc

Let $A$ be a unital C*-algebra and let $B\subseteq A$ be a unital C*-subalgebra. Suppose that there are mutually
orthogonal projections $p_{1},\ldots ,p_{m}\in B$ with sum $1$ such that

$$
B=\bigoplus_{i=1}^{m}ZAp_{i}.
$$

Then $B$ satisfies (NC). In particular, the standard diagonal $C(X)\otimes D_{m}$ in $C(X)\otimes M_{m}$ satisfies (NC).
:::

:::{prf:proof}
Fix $\varepsilon >0$. Choose $0<\eta <1$ so small that the polar unitary of
any $x$ with $\Vert x-1\Vert <\eta$ is within $\varepsilon$ of $1$, and
put $\delta :=\eta /m$. Given $u\in U(A)$ and $\beta \in \mathrm{Aut}(A|B)$,
put $\gamma :=\mathrm{Ad}(u)\circ \beta$ and assume that $\Vert \gamma -\mathrm{id}_{A}\Vert <\delta$. For $q_{i}:=\gamma (p_{i})$, set $x:=\sum_{i}q_{i}p_{i}$. Then $\Vert x-1\Vert <m\delta =\eta$ and $xp_{i}=q_{i}x$. The polar unitary $v$ of $x$ therefore satisfies

$$
\Vert v-1\Vert <\varepsilon ,\qquad vp_{i}v^{\ast }=q_{i}\quad (1\leq i\leq
m).
$$

Every automorphism of $A$ preserves $ZA$. Therefore

$$
\gamma (B)=\bigoplus_{i=1}^{m}ZAq_{i}=vBv^{\ast }.
$$

Since $\gamma (B)=uBu^{\ast }$, the unitary $v^{\ast }u$ normalises $B$ and
is within $\varepsilon$ of $u$.
:::

:::{prf:remark}
:label: rem-cp-nc-elementary

{prf:ref}`prop-cp-finite-dimensional-nc` and {prf:ref}`prop-cp-split-homogeneous-nc` are elementary and do not require $B$ to be a
masa or a Cartan subalgebra. For Cartan inclusions, the effective-groupoid
theorem below gives a uniform result without a global labelling of the
sheets, properness, or bounds on orbit size or isotropy.
:::

:::{prf:remark}
:label: rem-cp-nc-finite-factors

For masas of finite factors, the conclusion analogous to
that in {prf:ref}`def-cp-normalizer-correction`, where the operator norm
is replaced by the $2$-norm, is described by saying that a unitary which
“ almost normalises” a masa is close to a
normalising unitary.
:::

:::{prf:lemma}
:label: lem-cp-effective-distance-estimate

Let $G$ be a second-countable
locally compact Hausdorff effective étale groupoid with compact unit
space $X$, let $\Sigma$ be a twist over $G$, and put

$$
A=C_{r}^{\ast }(G;\Sigma ),\qquad D=C(X).
$$

Let $L\rightarrow G$ be the line bundle associated with $\Sigma$. Using the
canonical identification $L|_{X}\cong X\times\mathbb{C}$, the canonical
expectation is the faithful conditional expectation $E:A\rightarrow D$
determined on $C_{c}(G,L)$ by

$$
E(f)=f|_{X}\qquad \bigl(f\in C_{c}(G,L)\bigr).
$$

Then

$$
\Vert a-E(a)\Vert \leq \sup_{z\in U(D)}\Vert az-za\Vert \qquad (a\in A).
$$ (eq-cp-effective-distance-estimate)

In particular, $D$ satisfies metric normality with constant $1$.
:::

:::{prf:proof}
Let

$$
X_0:=\{x\in X:G_x^x=\{x\}\}.
$$

Effectiveness implies that $X_0$ is dense in $X$. To see this, choose a countable
cover of $G\setminus X$ by open bisections $(U_j)_{j\geq 1}$. For each $j$,
the set

$$
F_j:=\{s(\gamma):\gamma\in U_j,\ r(\gamma)=s(\gamma)\}
$$

is relatively closed in the open set $s(U_j)$, and it has empty interior:
otherwise, after restricting $U_j$, one would obtain a nonempty open subset
of $\mathrm{Iso}(G)\setminus X$, contrary to effectiveness. It follows that $F_j$ is nowhere dense in $X$. Since $X$ is a Baire space, the complement of $\bigcup_j F_j$ is dense, and this complement is precisely $X_0$. The
representation

$$
\pi_0:=\bigoplus_{x\in X_0}\lambda_x
$$

is faithful. Indeed, if $\pi_0(a)=0$, then

$$
E(a^{\ast}a)(x)=\Vert\lambda_x(a)\delta_x\Vert^2=0\qquad(x\in X_0).
$$

Continuity and density give $E(a^{\ast}a)=0$, and faithfulness of the
canonical expectation gives $a=0$. Hence

$$
\Vert a\Vert=\sup_{x\in X_0}\Vert\lambda_x(a)\Vert\qquad(a\in A).
$$ (eq-cp-free-regular-faithful)

Fix $x\in X_0$. Triviality of $G_x^x$ implies that $r:G_x\to Gx$ is
injective. On $\ell^2(G_x,L)$, let $\mathcal{M}_x$ be the algebra of all
operators diagonal with respect to the one-dimensional fibres indexed by $G_x$, and let

$$
Q_x:\mathcal{B}(\ell^2(G_x,L))\longrightarrow\mathcal{M}_x
$$

be the standard diagonal expectation. Directly from the regular
representation formula,

$$
Q_x(\lambda_x(a))=\lambda_x(E(a))\qquad(a\in A).
$$

The unitary group $\lambda_x(U(D))$ is strong-operator dense in $U(\mathcal{M}_x)$. To see this, prescribe arbitrary phases on finitely many coordinates.
Their ranges are distinct points of $X$, and a continuous circle-valued
function on $X$ with those values is obtained by first extending real
arguments and then exponentiating. On the other hand, $Q_x$ is obtained as
the weak-operator limit of the finite averages over diagonal sign changes on
larger and larger finite sets of coordinates. Thus, for each operator $b$, $Q_x(b)$ belongs to the weak-operator closed convex hull of $\{q
bq^{\ast}:q\in U(\mathcal{M}_x)\}$. Strong density of $\lambda_x(U(D))$
allows the latter diagonal unitaries to be replaced by unitaries in $\lambda_x(U(D))$: on unitaries, strong convergence entails strong$^{\ast}$
convergence, so $q\mapsto qbq^{\ast}$ is continuous from the strong topology
on $U(\mathcal{M}_x)$ to the weak operator topology. Weak lower
semicontinuity of the norm then gives

$$
\begin{aligned}
\Vert\lambda_x(a-E(a))\Vert &\leq\sup_{z\in U(D)}
\Vert\lambda_x(a)-\lambda_x(zaz^{\ast})\Vert \\
&\leq\sup_{z\in U(D)}\Vert az-za\Vert.
\end{aligned}
$$

Taking the supremum over $x\in X_0$ and using {eq}`eq-cp-free-regular-faithful` proves {eq}`eq-cp-effective-distance-estimate`.
:::

:::{prf:theorem}
:label: thm-cp-effective-twist-nc

Let $G$ be a second-countable locally compact
Hausdorff effective étale groupoid with compact unit space $X$, let $\Sigma$ be a twist over $G$, and put

$$
A=C_{r}^{\ast }(G;\Sigma ),\qquad D=C(X).
$$

If $0<\delta <1$, $u\in U(A)$, and $\beta \in \mathrm{Aut}(A|D)$ satisfy

$$
\Vert \mathrm{Ad}(u)\circ \beta -\mathrm{id}_{A}\Vert <\delta ,
$$

then there is $n\in U(A|D)$ such that

$$
\Vert u-n\Vert <2\delta .
$$

Consequently, $D$ has the normaliser-correction property.
:::

:::{prf:proof}
Let $L\rightarrow G$ be the line bundle associated with $\Sigma$, and use
the canonical contractive coefficient map

$$
j:C_{r}^{\ast }(G;\Sigma )\longrightarrow C_{0}(G,L),\qquad a\longmapsto
\widehat{a};
$$

Put

$$
\rho :=\Vert \mathrm{Ad}(u)\circ \beta -\mathrm{id}_{A}\Vert <\delta .
$$

Multiplication on the right by $u$ gives

$$
\Vert u\beta (f)-fu\Vert \leq \rho \qquad (f\in C(X),\ \Vert f\Vert \leq 1).
$$ (eq-cp-effective-twist-intertwining-defect)

Let $\varphi :X\rightarrow X$ be the homeomorphism induced by $\beta$, so
that

$$
\beta (f)=f\circ \varphi ^{-1}\text{,\qquad that is,\qquad }\beta
(f)(x)=f(\varphi ^{-1}(x))\qquad (f\in C(X),\ x\in X).
$$

For $x\in X$, let $\lambda _{x}$ be the regular representation on $\ell
^{2}(G_{x},L)$ and put $\xi _{x}:=\lambda _{x}(u)\delta _{x}$. This is a
unit vector whose $\gamma$-coordinate is $\widehat{u}(\gamma )$. Applying {eq}`eq-cp-effective-twist-intertwining-defect` to $\delta _{x}$ gives

$$
\biggl(\sum_{\gamma \in G_{x}}|f(\varphi ^{-1}(x))-f(r(\gamma ))|^{2}|\widehat{u}(\gamma )|^{2}\biggr)^{1/2}\leq \rho
$$ (eq-cp-effective-twist-column-estimate)

for $f$ in the unit ball of $C(X)$.

Let

$$
X_{0}:=\{x\in X:G_{x}^{x}=\{x\}\}.
$$

This set is dense by effectiveness; see {prf:ref}`lem-cp-effective-distance-estimate`. Fix $x\in X_{0}$. A finite-set
approximation in {eq}`eq-cp-effective-twist-column-estimate` shows first that
$\varphi ^{-1}(x)\in Gx$. Indeed, if this failed, then for every finite $F\subseteq G_{x}$ one could choose $f$ in the unit ball of $C(X)$ which is $1$ at $\varphi ^{-1} (x)$ and $-1$ on $r(F)$. Equation {eq}`eq-cp-effective-twist-column-estimate` would give

$$
4\sum_{\gamma \in F}|\widehat{u}(\gamma )|^{2}\leq \rho ^{2}.
$$

Letting $F$ exhaust the mass of the unit vector $\xi _{x}$ would yield $4\leq \rho ^{2}$, contrary to $\rho <1$. Since $G_{x}^{x}$ is trivial, there
is therefore a unique arrow $\gamma _{x}\in G_{x}$ such that $r(\gamma
_{x})=\varphi ^{-1}(x)$.

Now let $F$ range over the finite subsets of $G_{x}\setminus \{\gamma _{x}\}$. The same choice of $f$, equal to $1$ at $\varphi ^{-1}(x)$ and to $-1$ on $r(F)$, gives

$$
4\sum_{\gamma \in F}|\widehat{u}(\gamma )|^{2}\leq \rho ^{2}.
$$

Since $\Vert \xi _{x}\Vert =1$, passage to the supremum over $F$ gives

$$
|\widehat{u}(\gamma _{x})|\geq q:=\sqrt{1-\frac{\rho ^{2}}{4}}>\frac{\rho }{2}.
$$

The last inequality uses $\rho <1$.

The point at which neither properness nor an isotropy bound is needed is the
passage from $X_{0}$ to all of $X$. The canonical coefficient section $\widehat{u}$ belongs to $C_{0}(G,L)$, so

$$
K_{q}:=\{\gamma \in G:|\widehat{u}(\gamma )|\geq q\}
$$

is compact. Since $G$ is second-countable, this compact space is metrizable.
Fix $x\in X$, choose a sequence $(x_{k})$ in $X_{0}$ converging to $x$, and
consider the arrows $\gamma _{x_{k}}\in K_{q}$. After passing to a
subsequence, compactness gives $\gamma _{x_{k}}\rightarrow \gamma$ for some
$\gamma \in K_{q}$. Continuity of $s$, $r$, $\varphi$, and $|\widehat{u}|$
gives

$$
s(\gamma )=x,\qquad r(\gamma )=\varphi ^{-1}(x),\qquad |\widehat{u}(\gamma
)|\geq q.
$$ (eq-cp-effective-twist-extension-to-isotropy)

Set

$$
T:=\{\gamma \in G:|\widehat{u}(\gamma )|>\rho /2\}.
$$

If $r(\gamma )\neq \varphi ^{-1}(s(\gamma ))$, choose $f$ in the unit ball
of $C(X)$ which is $1$ at $\varphi ^{-1}(s(\gamma ))$ and $-1$ at $r(\gamma
)$. Taking the $\gamma$-coefficient in {eq}`eq-cp-effective-twist-intertwining-defect` and using contractivity of
the coefficient map gives

$$
2|\widehat{u}(\gamma )|=|\widehat{u\beta (f)-fu}(\gamma )|\leq \rho .
$$

Hence

$$
T\subseteq \{\gamma \in G:r(\gamma )=\varphi ^{-1}(s(\gamma ))\}.
$$ (eq-cp-effective-twist-matching-set)

The set $T$ is open, and {eq}`eq-cp-effective-twist-extension-to-isotropy`
shows that it contains at least one arrow with each source.

Effectiveness shows that it contains at most one. Indeed, if distinct $\gamma ,\eta \in T$ had the same source, then {eq}`eq-cp-effective-twist-matching-set` would give them the same range.
Choose disjoint open bisections $U,V\subseteq T$ through $\gamma ,\eta$ and
restrict them to have the same source. Corresponding arrows then have the
same range, so

$$
UV^{-1}\subseteq \mathrm{Iso}(G)
$$

would be an open set containing the nonunit isotropy arrow $\gamma \eta
^{-1}$, a contradiction. Thus $T$ contains exactly one arrow with each
source. Since $\varphi$ is a homeomorphism, it also contains exactly one
arrow with each range. It is therefore an open full bisection. The map $s|_{T}:T\rightarrow X$ is a homeomorphism, so $T$ is compact and hence
clopen.

Restrict $\widehat{u}$ to $T$ and extend by zero. The resulting $v\in
C_{c}(G,L)$ is supported on a full bisection and is bounded away from zero
there: the arrow supplied by {eq}`eq-cp-effective-twist-extension-to-isotropy`
is the unique arrow in $T$ with its source, so $|\widehat{u}|\geq q$
throughout $T$. Thus $v^{\ast }v$ and $vv^{\ast }$ are invertible in $D$,
and

$$
w:=v(v^{\ast }v)^{-1/2}
$$

is a unitary normaliser of $D$. Moreover,

$$
w\beta (f)=fw\qquad (f\in D).
$$ (eq-cp-effective-twist-exact-intertwiner)

Set $a:=w^{\ast }u$. From the original defect and {eq}`eq-cp-effective-twist-exact-intertwiner`,

$$
\sup_{z\in U(D)}\Vert az-za\Vert \leq \rho .
$$

{prf:ref}`lem-cp-effective-distance-estimate` gives

$$
\Vert a-E(a)\Vert \leq \rho <\delta .
$$

Put $d:=E(a)$. Since $a$ is unitary and $\Vert a-d\Vert <1$, $d$ is
invertible. Its polar unitary $z:=d|d|^{-1}$ belongs to $U(D)$. If $\eta
:=\Vert a-d\Vert$, then

$$
1-\eta \leq |d|\leq 1+\eta ,
$$

and hence

$$
\Vert d-z\Vert =\Vert |d|-1\Vert \leq \eta .
$$

Therefore $n:=wz$ belongs to $U(A|D)$ and

$$
\Vert u-n\Vert =\Vert a-z\Vert \leq 2\eta \leq 2\rho <2\delta .
$$

For a prescribed (NC) tolerance $\varepsilon$, choose

$$
\delta <\min \left\{ 1,\frac{\varepsilon }{2}\right\} .
$$
:::

:::{prf:corollary}
:label: cor-cp-cartan-nc

Suppose that $A$ is a separable unital C*-algebra and
that $B\subseteq A$ is a Cartan subalgebra. Then:

1. $B$ satisfies metric normality with constant $1$;
2. $B$ has the normaliser-correction property.
:::

:::{prf:proof}
By {prf:ref}`thm-renault-cartan`, every separable unital Cartan pair is the pair associated with a
twist over a second-countable locally compact Hausdorff *topologically
principal* étale groupoid $G$; such a groupoid is effective by {prf:ref}`prop-effective-topologically-principal`, and its unit space $G^{(0)}$ is
compact because $C_{0}(G^{(0)})\cong B$ is unital. {prf:ref}`lem-cp-effective-distance-estimate` gives (1), and {prf:ref}`thm-cp-effective-twist-nc` gives (2).
:::

:::{prf:example}
:label: ex-cp-nc-without-uep

Let an irrational rotation define a free action $\mathbb{Z}\curvearrowright
\mathbb{T}$, and let $\mathbb{Z}/2\mathbb{Z}\curvearrowright \mathbb{T}$ act
by reflection $z\mapsto \overline{z}$. Form the product of the two
transformation groupoids:

$$
G:=\bigl(\mathbb{Z}\ltimes \mathbb{T}\bigr)\times \bigl((\mathbb{Z}/2\mathbb{Z})\ltimes \mathbb{T}\bigr).
$$

Then $G$ is second-countable, locally compact, Hausdorff, effective, and étale, with compact unit space $\mathbb{T}^{2}$. It is nonproper because its
first factor is nonproper. Its isotropy is trivial away from the two
reflection-fixed circles and has order two on those circles. Thus

$$
\sup_{x\in G^{(0)}}|G_{x}^{x}|=2.
$$

For the trivial twist, $C(\mathbb{T}^{2})\subseteq C_{r}^{\ast }(G)$ is a
maximal abelian subalgebra of $C_{r}^{\ast }(G)$ and has the
normaliser-correction property by {prf:ref}`thm-cp-effective-twist-nc`, but
it does not satisfy (UEP), since its Weyl groupoid $G$ is not
principal; see {prf:ref}`prop-cstar-diagonal`.
:::

:::{prf:remark}
:label: rem-cp-kadison-kastler

For C*-subalgebras $C_{1},C_{2}$ of a fixed C*-algebra, their *Kadison–Kastler distance
*$d_{\mathrm{KK}}$ is the Hausdorff distance between their closed unit balls. In the context of
{prf:ref}`thm-cp-effective-twist-nc`, put $\gamma =\mathrm{Ad}(u)\circ \beta$ and
$\rho =\Vert \gamma -\mathrm{id}_{A}\Vert$ as in the theorem. Since $\gamma (D)=uDu^{\ast }$ and
$\Vert \gamma ^{-1}-\mathrm{id}_{A}\Vert =\rho$, the hypothesis implies the two-sided estimate

$$
d_{\mathrm{KK}}(D,uDu^{\ast })\leq \rho .
$$

Thus {prf:ref}`thm-cp-effective-twist-nc` lies naturally beside the uniform
perturbation theory of operator algebras, which asks when two
C*-subalgebras at small distance
$d_{\mathrm{KK}}$ are conjugate by a unitary close to $1$. The conclusion here retains substantially
more of the Cartan structure.
:::

:::{prf:remark}
:label: rem-cp-normaliser-supports

For exact normalisers of a Cartan subalgebra, the supports in the Weyl groupoid
identify the associated partial homeomorphisms with open bisections. There is a converse: for Hausdorff étale groupoids, the property that normalisers in every reduced twisted
groupoid C*-algebra have open-bisection support is equivalent to
effectiveness.
:::

:::{prf:remark}
:label: rem-cp-nc-perturbative

{prf:ref}`thm-cp-effective-twist-nc` is perturbative: it extracts a full bisection and a unitary
normaliser from a uniform approximate intertwining relation. A finite-dimensional C*-algebra
that is nearly included in another C*-algebra is carried into it by conjugation, and this
extends to finite subspaces of AF algebras; in both cases the implementer is a partial isometry.
For general masas of type $\mathrm{II}_{1}$ factors, uniform closeness of masas in $2$-norm
controls the $2$-norm distance to the normaliser.

There are two closer operator-norm comparisons. First, spatial conjugacy in
the generated von Neumann algebra holds for any two close C*-algebras, provided that they
have continuous trace or are separable nuclear C*-algebras.
This does not place a uniformly small implementing unitary in the original
C*-algebra. Second, for near inclusions of injective von Neumann algebras there
is a small unitary in the generated von Neumann algebra, which can be used to
transport Cartan masas between close type $\mathrm{II}_{1}$ factors. Passing to a von Neumann envelope,
however, loses the conclusion that the correction belongs to $C_{r}^{\ast
}(G;\Sigma )$ and has full-bisection support. A third operator-norm
comparison comes from uniform Roe algebras, which are the reduced
C*-algebras of the principal, hence effective, coarse groupoids of
bounded-geometry metric spaces. For an infinite such space $X$, the unit
space is the compact space $\beta X$, but the groupoid is not second
countable. Under geometric hypotheses on $X$, Roe Cartan
subalgebras of uniform Roe algebras are unique up to an automorphism, and up to a
unitary under stronger hypotheses. The proofs pass through von Neumann techniques
and truncations of exact normalisers, and do not contain a uniform estimate
turning an approximate relative intertwiner into an exact normaliser. Since
second countability fails in this infinite coarse setting, {prf:ref}`thm-cp-effective-twist-nc` does not apply to them; conversely, these geometric
hypotheses are not available for arbitrary
Cartan pairs.
:::

:::{prf:remark}
:label: rem-cp-nc-finite-index

Close intermediate subalgebras of certain
finite-index inclusions are conjugate by a small unitary
of the fixed ambient C*-algebra.
Those finite-index hypotheses are not available for arbitrary Cartan pairs.
There is also a linear-space analogue in the hyperreflexivity theory of
ternary masa-bimodules: one controls distance to a weak-* closed bimodule in
$\mathcal{B}(H)$. Such a result neither
produces a unitary nor keeps the correcting operator in the original reduced
C*-algebra.
:::

(sec-cp-derivations)=
### Derivations preserving a masa

Metric normality makes the derivations preserving a masa, together with the inner
derivations, a closed subspace; this is an elementary closed-range argument.

:::{prf:theorem}
:label: thm-cp-derivation-closed

Suppose $A$ is a separable unital C*-algebra,
and that $B$ is a masa in $A$ that satisfies metric normality. Then

$$
\mathrm{inn}(A)+\mathrm{aut}(A|B)
$$

is a norm-closed real linear subspace of $\mathrm{aut}(A)$.
:::

:::{prf:proof}
Suppose that $B$ satisfies metric normality with constant $C>0$, and let

$$
S:iA_{\mathrm{sa}}\longrightarrow \mathcal{B}(B,A),\qquad S(k)=\mathrm{ad}(k)|_{B}
$$

be as in {prf:ref}`cor-cp-metric-normality-skew`, so that $\ker (S)=iB_{\mathrm{sa}}$ and $\mathrm{ran}(S)$ is closed in $\mathcal{B}(B,A)$.

Let

$$
R:\mathrm{aut}(A)\longrightarrow\mathcal{B}(B,A), \qquad R(\delta)=\delta|_B.
$$

This is a bounded real-linear map of norm at most one. A bounded derivation
from the abelian C*-algebra $B$ into itself is zero, so

$$
\mathrm{aut}(A|B)=\ker(R).
$$

Furthermore,

$$
R(\mathrm{inn}(A))=\{\mathrm{ad}(k)|_B:k\in iA_{\mathrm{sa}}\}=\mathrm{ran}(S)
$$

is closed in $\mathcal{B}(B,A)$.

Finally,

$$
\mathrm{inn}(A)+\mathrm{aut}(A|B)=R^{-1}(\mathrm{ran}(S)).
$$

Indeed, if $R(\delta)=S(k)$, then $\delta-\mathrm{ad}(k)$ vanishes on $B$
and belongs to $\mathrm{aut}(A|B)$. The displayed space is therefore the
inverse image of a closed subspace under the continuous map $R$.
:::

:::{prf:corollary}
:label: cor-cp-derivations-closed-cartan

Suppose that $A$ is a separable unital C*-algebra and that $B\subseteq A$ is
either a Cartan subalgebra or a masa with the unique extension property.
Then

$$
\mathrm{aut}(A\Vert B)=\mathrm{inn}(A)+\mathrm{aut}(A|B)
$$

is norm closed in $\mathrm{aut}(A)$.
:::

:::{prf:proof}
In either case $B$ satisfies metric normality with constant one, by
{prf:ref}`cor-cp-cartan-nc`(1) or {prf:ref}`lem-cp-uep-estimate`(2). The
conclusion thus follows from {prf:ref}`thm-cp-derivation-closed`.
:::

% history

Averages over the unitary group go back to Dixmier's approximation theorem of 1949
{cite:p}`Dixmier1949`. The property named after Dixmier was studied for C*-algebras by Haagerup
and Zsidó, who proved it for simple unital algebras with at most one tracial state
{cite:p}`HaagerupZsido1984`, and by Archbold, Robert, and Tikuisis
{cite:p}`ArchboldRobertTikuisis2017`. Conditional expectations of operator algebras were studied
by Umegaki in 1954 {cite:p}`Umegaki1954`, and projections of norm one by Tomiyama in 1957
{cite:p}`Tomiyama1957`; the definition given here is that of Frank and Kirchberg (p. 87 of
{cite}`FrankKirchberg1998`).

Vershik introduced Cartan subalgebras of von Neumann algebras in 1971 {cite:p}`Vershik1971`, and
Feldman and Moore showed in 1977 that they correspond to twisted measured equivalence relations
{cite:p}`FeldmanMoore1977II`; see p. 29 and Definition 2.1 of {cite}`Renault2008`. For
C*-algebras, Zeller-Meier had found in 1968 when a commutative algebra is maximal abelian in its
reduced crossed product by a discrete group (Proposition 4.14 of {cite}`ZellerMeier1968`), and
the diagonalisation of AF algebras is a method of Strătilă and Voiculescu
{cite:p}`StratilaVoiculescu1975`. Kumjian introduced the normaliser, regular subalgebras, and
C*-diagonals in 1986 and showed that the diagonals of separable C*-algebras correspond to the
twists over principal groupoids {cite:p}`Kumjian1986`. The original definition (Definition
3$^{\circ}$ of {cite}`Kumjian1986`) uses free normalisers, as {prf:ref}`def-cp-kumjian-diagonal`
does, and is equivalent to the later ones (p. 359 of {cite}`Pitts2017`). Renault extended the
theory in 2008 to topologically principal groupoids, with the definition of Cartan subalgebra
that is used here, and proved {prf:ref}`thm-renault-cartan` (Theorems 5.2 and 5.9 of
{cite}`Renault2008`). Principal groupoids are defined there in Definition 3.5 of
{cite}`Renault2008`, regular subalgebras in Definition 4.5(ii) of {cite}`Renault2008`, and the
expectation onto a Cartan subalgebra is identified by means of Proposition 4.7, Corollary
5.6(ii), and Theorem 5.9 of {cite}`Renault2008`. The remark that the algebra of a minimal
homeomorphism of the Cantor set may have uncountably many Cartan subalgebras, no two of them
conjugate, is credited to Putnam in Section 6.1 of {cite}`Renault2008`. Regular subalgebras are
defined by the dense span of their normalisers in Definition 3.8 and Remark 3.9 of
{cite}`BrownFullerPittsReznikoff2024`.

The unique extension of pure states was introduced as a property of subalgebras by Anderson in
1979 {cite:p}`Anderson1979`. Archbold, Bunce, and Gregson characterised it in 1982 by averages
over the unitary group (Corollary 2.7 of {cite}`ArchboldBunceGregson1982`); see also Theorem 3.7
of {cite}`DonsigPitts2008`. Pitts and Zarikian studied unique extensions and unique expectations
for general inclusions {cite:p}`PittsZarikian2015`. Pseudo-expectations of regular inclusions
were studied by Pitts, who proved that a regular maximal abelian subalgebra has only one
(Theorem 3.5 and Remark 3.8 of {cite}`Pitts2017`), that it is covariant (Proposition 3.14 and
the discussion preceding it of {cite}`Pitts2017`), and that regularity alone gives no
conditional expectation (Example 1.2 of {cite}`Pitts2017`). Examples of expectations that are
not faithful are in Corollary 2.9, Theorem 3.1, and Remark 3.2 of {cite}`ExelPittsZarikian2023`
and in Examples 3.15(ii)(c) of {cite}`BrownFullerPittsReznikoff2024`. The name invariant
conditional expectation is that of Brown, Fuller, Pitts, and Reznikoff (Definition 3.13 of
{cite}`BrownFullerPittsReznikoff2024`; Example 3.8 and the discussion following Notation 3.9 of
{cite}`BrownFullerPittsReznikoff2025`); Crytser and Nagy say that the expectation is normalised
(Definition 2.5 and Theorem 2.7 of {cite}`CrytserNagy2017`). The Weyl group of an expectation of
von Neumann algebras is due to Argerami and Stojanoff (Definition 2.1 and Proposition 2.6 of
{cite}`ArgeramiStojanoff1999`).

The unitary normalisers, local closure, normaliser correction, and the results on them are due to
LogicArtificialis. They come from a preprint of 2026, posted on Zenodo, which has not been
refereed {cite:p}`LupiniNormalizer2026`; the comparison of the two definitions of a C*-diagonal
is also in Proposition 4.16 of {cite}`LupiniNormalizer2026`. The proofs use Theorem 2.1 of
{cite}`Effros1965`, Section 2.2 of {cite}`Gao2009`, and Lemma 7.2 of
{cite}`LupiniDerivationLength2026v3`. That the units with trivial isotropy are dense in an
effective groupoid is also Lemma 3.1 of {cite}`BrownClarkFarthingSims2014`. Metric normality was
defined by Hadwin and Shen in 2014 (p. 530 of {cite}`HadwinShen2014`). They proved it for the
maximal abelian subalgebras of a von Neumann algebra, with constant at most $1$ (Corollary 5 of
{cite}`HadwinShen2014`), and asked in which unital C*-algebras every maximal abelian subalgebra
has it (Question 2, p. 551 of {cite}`HadwinShen2014`). The corresponding constant for the centre
is that of Somerset (Theorem 4.4 and Corollary 4.6 of {cite}`Somerset1993`). The argument by
amenability in {prf:ref}`rem-cp-metric-normality-johnson` rests on a theorem of Johnson of 1972
(Section 8, p. 85 of {cite}`Johnson1972`). That a commutative C*-algebra has no nonzero bounded
derivation follows from the theorem of Singer and Wermer of 1955 {cite:p}`SingerWermer1955`, in
which Thomas removed the assumption of boundedness in 1988 {cite:p}`Thomas1988`. For the
zero–two law see also Theorem 7 of {cite}`KadisonRingrose1967`.

Kadison and Kastler defined the distance between operator algebras in 1972 (Definition A, p. 39
of {cite}`KadisonKastler1972`) and conjectured that close algebras are unitarily conjugate. This
question was taken up by Christensen {cite:p}`Christensen1977Perturbation`, whose paper of 1980
treats near inclusions of injective von Neumann algebras (Theorem 4.3, p. 256 of
{cite}`Christensen1980`), of finite-dimensional C*-algebras (Theorem 5.3, pp. 259–260 of
{cite}`Christensen1980`), and of finite subspaces of AF algebras (Proposition 6.6, p. 264 of
{cite}`Christensen1980`). Phillips and Raeburn answered it for continuous trace in 1981 (Theorem
4.22, p. 69 of {cite}`PhillipsRaeburn1981`), and Christensen, Sinclair, Smith, White, and Winter
for separable nuclear C*-algebras in 2012 {cite:p}`ChristensenSinclairSmithWhiteWinter2012`; for
the stability of invariants see {cite}`ChristensenSinclairSmithWhite2010`, and for Cartan
subalgebras of factors of type $\mathrm{II}_1$ see Theorem 2.1 of
{cite}`CameronChristensenSinclairSmithWhiteWiggins2017`. The estimates in the $2$-norm are due
to Sinclair and Smith {cite:p}`SinclairSmith2001` and to Popa, Sinclair, and Smith
{cite:p}`PopaSinclairSmith2004`. White and Willett proved the uniqueness of Roe Cartan
subalgebras in 2020 {cite:p}`WhiteWillett2020`; for the rigidity of uniform Roe algebras see
{cite}`BaudierBragaFarahKhukhroVignatiWillett2022`. Intermediate subalgebras of finite index
were compared by Ino and Watatani {cite:p}`InoWatatani2014` and by Dickson
{cite:p}`Dickson2014`, and the hyperreflexivity of masa-bimodules is in
{cite}`EleftherakisLeveneTodorov2016`. The supports of normalisers were described by Renault
(Propositions 4.8 and 4.13 of {cite}`Renault2008`); that this characterises effective groupoids
was proved in 2023 by Armstrong, Brown, Clark, Courtney, Lin, McCormick, and Ramagge (Theorem 3.1
of {cite}`ArmstrongBrownClarkCourtneyLinMcCormickRamagge2023`).
