(sec-factorisation-of-completely-bounded-maps)=
# Extension and factorisation of completely bounded maps

A completely bounded map from a space of operators into the bounded operators on a Hilbert space is a representation, followed by the
multiplication with one bounded operator on the left and another one on the right. Such a map also extends to every larger space of
operators with the same completely bounded norm.

For example, the transposition of the $n\times n$ matrices has the completely bounded norm $n$, and it is not completely positive for
$n\geq2$. We have $x^{\mathrm{t}}=\sum_{i,j}e_{ij}xe_{ij}$. This sum has the form $V^*\pi(x)W$, where $\pi(x)$ is the diagonal matrix with
$n^2$ entries $x$, and $V$ and $W$ are $\sqrt{n}$ times isometries ({prf:ref}`ex-transpose-factorisation`).

This page contains, as its main results, Wittstock's extension theorem ({prf:ref}`thm-cb-extension`), the Wittstock–Haagerup–Paulsen
factorisation theorem ({prf:ref}`thm-cb-factorisation`), Wittstock's decomposition of a completely bounded map into completely positive maps
({prf:ref}`thm-cb-decomposition`), and an estimate for maps into $B(H)$ or into a nuclear C*-algebra. It bounds the distance from a unital
map that respects adjoints and has completely bounded norm at most $1+\delta$ to the unital completely positive maps, with a constant that
does not depend on the dimension ({prf:ref}`lem-perturbation-ucp`).

It also contains the operator system of matrices of size two that turns complete contractions into completely positive maps
({prf:ref}`def-paulsen-system` and {prf:ref}`lem-paulsen-system`), the ranges for which the extension theorem holds
({prf:ref}`cor-cb-extension-injective` and {prf:ref}`ex-cb-extension-fails`), the dual of a subspace as a quotient of the dual
({prf:ref}`cor-restriction-complete-quotient`), the dilation of the complete contractions that preserve the unit
({prf:ref}`cor-unital-contraction-dilation`), and an example in which the estimate of {prf:ref}`lem-perturbation-ucp` is attained
({prf:ref}`ex-perturbation-ucp-optimal`).

**Conventions.** The conventions and the notation are those of [](#sec-operator-spaces-and-operator-systems). In particular, all spaces are
complex, inner products are linear in the first variable, the matrix units are denoted by $e_{ij}$, and $u_n$ applies the linear map $u$ to
every entry of an $n\times n$ matrix. For $a\in M_n$ and an element $x$ of a linear space $V$ the matrix $a\otimes x\in M_n(V)$ has the
entries $a_{ij}x$. For a Hilbert space $H$ we identify $M_n(B(H))$ with $B(H^n)$ ({prf:ref}`prop-matrix-homomorphisms`). A linear map $u$
between spaces with units is unital if $u(1)=1$. The Hilbert space $\{0\}$ is allowed.

(sec-paulsen-system)=
## The operator system of an operator space

:::{prf:definition} The Paulsen system
:label: def-paulsen-system

Let $A$ be a C*-algebra with unit $1\neq0$, and let $E$ be a linear subspace of $A$. The *Paulsen system* of $E$ is

$$
\mathcal{S}(E)=\left\{\begin{pmatrix}\lambda1&x\\y^*&\mu1\end{pmatrix}:\lambda,\mu\in\mathbb{C},\ x,y\in E\right\}\subseteq M_2(A).
$$

It is a linear subspace of $M_2(A)$ that contains the unit and the adjoints of its elements. So it is an operator system
({prf:ref}`def-operator-system`).

Let $B$ be a C*-algebra with unit $1\neq0$, and let $u\colon E\to B$ be a linear map. The matrix above determines $\lambda$, $\mu$, $x$, and
$y$. So the map

$$
\tilde u\colon\mathcal{S}(E)\to M_2(B),\qquad
\tilde u\begin{pmatrix}\lambda1&x\\y^*&\mu1\end{pmatrix}=\begin{pmatrix}\lambda1&u(x)\\u(y)^*&\mu1\end{pmatrix},
$$

is well defined. It is linear, because $c\,u(y)^*=u(\bar cy)^*$ for $c\in\mathbb{C}$, and it is unital.
:::

The next lemma is the reason for this construction. A condition on the norms of the matrices over $E$ becomes a condition on the order of
the matrices over $\mathcal{S}(E)$, and the theorems on completely positive maps can be applied.

:::{prf:lemma} Complete contractions and completely positive maps
:label: lem-paulsen-system

Let $A$ and $B$ be C*-algebras with units $1\neq0$, let $E$ be a linear subspace of $A$, and let $u\colon E\to B$ be a linear map.

1. The map $\tilde u$ is completely positive if and only if $u$ is a complete contraction.
1. If $u$ is a complete isometry, then $\tilde u$ is a unital complete order isomorphism of $\mathcal{S}(E)$ onto $\mathcal{S}(u(E))$.
1. Let $B=B(H)$ for a Hilbert space $H\neq0$, so that $M_2(B)=B(H^2)$, and let $u$ be a complete contraction. Then there is a unital
   completely positive map $\Phi\colon M_2(A)\to B(H^2)$ with $\Phi(z)=\tilde u(z)$ for all $z\in\mathcal{S}(E)$.
:::

:::{prf:proof}
(1) Let $n\geq1$. The exchange of the two pairs of indices is a $*$-isomorphism of $M_n(M_2(A))$ onto $M_2(M_n(A))$. An element of
$M_n(\mathcal{S}(E))$ has at the place $(i,j)$ an entry

$$
\begin{pmatrix}\alpha_{ij}1&x_{ij}\\y_{ji}^*&\beta_{ij}1\end{pmatrix}\qquad\text{with }\alpha_{ij},\beta_{ij}\in\mathbb{C}\text{ and }x_{ij},y_{ji}\in E.
$$

So the isomorphism maps $M_n(\mathcal{S}(E))$ onto the set of the matrices

$$
z=\begin{pmatrix}\alpha\otimes1&x\\y^*&\beta\otimes1\end{pmatrix}\in M_2(M_n(A)),\qquad\alpha,\beta\in M_n,\quad x,y\in M_n(E),
$$ (eq-paulsen-shuffle)

and after the same exchange for $B$ the map $\tilde u_n$ becomes

$$
z\mapsto\tilde u_n(z)=\begin{pmatrix}\alpha\otimes1&u_n(x)\\u_n(y)^*&\beta\otimes1\end{pmatrix}.
$$

Let $u$ be a complete contraction, and let the matrix $z$ in {eq}`eq-paulsen-shuffle` be positive. Then $z^*=z$, and so $y=x$. By
{prf:ref}`thm-positive-matrices`, applied to the C*-algebra $M_n(A)$ and to the pairs $(1,0)$ and $(0,1)$ of its elements, $\alpha\otimes1$
and $\beta\otimes1$ are positive. The map $\alpha\mapsto\alpha\otimes1$ is an injective $*$-homomorphism of $M_n$ into $M_n(A)$. So $\alpha$
and $\beta$ are positive in $M_n$ ({prf:ref}`prop-homomorphism-order`). Let $\varepsilon>0$. The matrices
$\alpha_\varepsilon=\alpha+\varepsilon1$ and $\beta_\varepsilon=\beta+\varepsilon1$ are positive and invertible. We put

$$
t=\alpha_\varepsilon^{-1/2}x\beta_\varepsilon^{-1/2}\in M_n(E),\qquad
d=\begin{pmatrix}\alpha_\varepsilon^{1/2}\otimes1&0\\0&\beta_\varepsilon^{1/2}\otimes1\end{pmatrix}.
$$

Then

$$
z+\varepsilon1=\begin{pmatrix}\alpha_\varepsilon\otimes1&x\\x^*&\beta_\varepsilon\otimes1\end{pmatrix}
=d\begin{pmatrix}1&t\\t^*&1\end{pmatrix}d.
$$

As $z+\varepsilon1\geq0$ and $d$ is self-adjoint and invertible, {prf:ref}`cor-order-conjugation` shows that the last matrix with the
entries $1$, $t$, $t^*$, and $1$ is positive. So $\|t\|\leq1$ by {prf:ref}`prop-two-by-two-positive`, and hence $\|u_n(t)\|\leq1$. Since $u$
is linear, it commutes with the multiplication by scalar matrices, and $u_n(t)=\alpha_\varepsilon^{-1/2}u_n(x)\beta_\varepsilon^{-1/2}$. The
same two results, applied in the other direction, show that

$$
\tilde u_n(z)+\varepsilon1=\begin{pmatrix}\alpha_\varepsilon\otimes1&u_n(x)\\u_n(x)^*&\beta_\varepsilon\otimes1\end{pmatrix}
=d'\begin{pmatrix}1&u_n(t)\\u_n(t)^*&1\end{pmatrix}d'\geq0,
$$

where $d'$ is the matrix in $M_2(M_n(B))$ that is given by the formula for $d$. We let $\varepsilon$ tend to $0$. The positive elements form
a closed set ({prf:ref}`prop-positive-cone-closed`), and so $\tilde u_n(z)\geq0$. Hence $\tilde u$ is completely positive.

Conversely, let $\tilde u$ be completely positive, and let $x\in M_n(E)$ with $\|x\|\leq1$. The matrix $z$ in {eq}`eq-paulsen-shuffle` with
$\alpha=\beta=1$ and $y=x$ is positive by {prf:ref}`prop-two-by-two-positive`. So $\tilde u_n(z)$ is positive, and the same proposition
gives $\|u_n(x)\|\leq1$. Hence $\|u_n\|\leq1$ for all $n$.

(2) The maps $u\colon E\to u(E)$ and $u^{-1}\colon u(E)\to E$ are complete contractions. By (1) the unital maps $\tilde u$ and
$\widetilde{u^{-1}}$ are completely positive, and they are inverse to each other.

(3) By {prf:ref}`thm-gelfand-naimark` we may assume that $A$ is a C*-subalgebra of $B(K)$ for a Hilbert space $K$. The unit of $A$ is a
projection in $B(K)$, and $A$ acts on its range. So we may replace $K$ by this range and assume that the unit of $A$ is the identity of $K$.
Then $M_2(A)$ is a C*-subalgebra of $B(K^2)$ that contains the identity, and $\mathcal{S}(E)$ is an operator system in $M_2(A)$. By (1) the
map $\tilde u\colon\mathcal{S}(E)\to B(H^2)$ is completely positive. By {prf:ref}`thm-arveson-extension` it extends to a completely positive
map $\Phi\colon M_2(A)\to B(H^2)$. As $\mathcal{S}(E)$ contains the unit, $\Phi$ is unital.
:::

By (2) the Paulsen system depends only on the matrix norms of $E$, and not on the C*-algebra $A$ in which $E$ lies. Part (3) rests on
Arveson's extension theorem, which is stated without proof on [](#sec-completely-positive). The proofs of the theorems below use part (3),
and hence that theorem.

(sec-cb-extension)=
## The extension theorem

:::{prf:theorem} Wittstock's extension theorem
:label: thm-cb-extension

Let $F$ be an operator space, let $E$ be a linear subspace of $F$, let $H$ be a Hilbert space, and let $u\colon E\to B(H)$ be a completely
bounded map. Then there is a completely bounded map $\hat u\colon F\to B(H)$ with $\hat u(x)=u(x)$ for all $x\in E$ and $\|\hat
u\|_{\mathrm{cb}}=\|u\|_{\mathrm{cb}}$.
:::

:::{prf:proof}
If $u=0$, let $\hat u=0$. Let $u\neq0$. Then $H\neq0$, and we may divide $u$ by its norm and assume that $\|u\|_{\mathrm{cb}}=1$. By
{prf:ref}`def-operator-space` we may also assume that $F$ is a subspace of $A=B(K)$ for a Hilbert space $K\neq0$. Let $\Phi\colon M_2(A)\to
B(H^2)$ be the map of {prf:ref}`lem-paulsen-system`(3) for $E\subseteq A$. Let $\iota_1,\iota_2\colon H\to H^2$ be the isometries onto the
two coordinates, and let

$$
\hat u(x)=\iota_1^*\,\Phi(e_{12}\otimes x)\,\iota_2\qquad(x\in F).
$$

This is the entry of $\Phi(e_{12}\otimes x)$ at the place $(1,2)$. For $x\in E$ we have $e_{12}\otimes x\in\mathcal{S}(E)$ and
$\Phi(e_{12}\otimes x)=\tilde u(e_{12}\otimes x)=e_{12}\otimes u(x)$, and so $\hat u(x)=u(x)$.

Let $x=[x_{ij}]\in M_n(F)$, and let $y=[e_{12}\otimes x_{ij}]\in M_n(M_2(A))$. The exchange of the two pairs of indices turns $y$ into
$e_{12}\otimes x\in M_2(M_n(A))$. So $\|y\|=\|x\|$ by {prf:ref}`prop-operator-space-matrix-norms`. The unital completely positive map $\Phi$
is a complete contraction ({prf:ref}`prop-unital-complete-contraction`(1)). So $\|\Phi_n(y)\|\leq\|x\|$. For $j=1,2$ let
$\iota_j^{(n)}\colon H^n\to(H^2)^n$ be the isometry that applies $\iota_j$ to every coordinate. Then $\hat
u_n(x)=(\iota_1^{(n)})^*\Phi_n(y)\iota_2^{(n)}$, and so $\|\hat u_n(x)\|\leq\|x\|$. Hence $\|\hat u\|_{\mathrm{cb}}\leq1$. As $\hat u$
extends $u$, equality holds.
:::

For $H=\mathbb{C}$ this is the Hahn–Banach theorem, because the completely bounded norm of a functional is its norm
({prf:ref}`prop-cb-functional`(1)). The following corollary describes the ranges that can take the place of $B(H)$.

:::{prf:corollary} Ranges with the extension property
:label: cor-cb-extension-injective

Let $H$ be a Hilbert space, and let $D$ be a linear subspace of $B(H)$. The following conditions are equivalent.

1. There is a linear map $P\colon B(H)\to D$ with $P(d)=d$ for all $d\in D$ and $\|P\|_{\mathrm{cb}}\leq1$.
1. For every operator space $F$, every linear subspace $E$ of $F$, and every $u\in CB(E,D)$ there is a map $\hat u\in CB(F,D)$ with $\hat
   u|_E=u$ and $\|\hat u\|_{\mathrm{cb}}=\|u\|_{\mathrm{cb}}$.
:::

:::{prf:proof}
Let (1) hold, and let $u\in CB(E,D)$. By {prf:ref}`thm-cb-extension` the map $u$ has an extension $w\colon F\to B(H)$ with
$\|w\|_{\mathrm{cb}}=\|u\|_{\mathrm{cb}}$. Then $\hat u=Pw$ extends $u$, and $\|\hat u\|_{\mathrm{cb}}\leq\|u\|_{\mathrm{cb}}$
({prf:ref}`prop-cb-norm-operator-spaces`(3)). The other inequality holds because $\hat u$ extends $u$.

Let (2) hold. The identity of $D$ is a complete contraction. Its extension $P\colon B(H)\to D$ for $E=D$ and $F=B(H)$ satisfies (1).
:::

A C*-algebra $D\subseteq B(H)$ that satisfies these conditions is called *injective*. By (2) this depends only on $D$, and not on the
Hilbert space $H$ on which $D$ acts. Not every C*-algebra is injective.

:::{prf:example} A range without the extension property
:label: ex-cb-extension-fails

The C*-algebra $\ell^\infty$ of the bounded complex sequences contains the C*-algebra $c_0$ of the sequences that converge to $0$. The
identity $u\colon c_0\to c_0$ is completely bounded with $\|u\|_{\mathrm{cb}}=1$. It does not have a bounded extension $\ell^\infty\to c_0$,
because such an extension would be a bounded projection of $\ell^\infty$ onto $c_0$, against {prf:ref}`thm-phillips-sobczyk`. So $B(H)$
cannot be replaced by an arbitrary C*-algebra in {prf:ref}`thm-cb-extension`, even if one allows a larger norm of the extension.
:::

:::{prf:corollary} The dual of a subspace
:label: cor-restriction-complete-quotient

Let $F$ be an operator space, let $E$ be a linear subspace of $F$, and let $r\colon F^*\to E^*$ be the restriction of functionals. For every
$n\geq1$ and every $f\in M_n(E^*)$ there is an element $g\in M_n(F^*)$ with $r_n(g)=f$ and $\|g\|=\|f\|$. So $r$ is a complete contraction
and a complete quotient map, and it induces a completely isometric isomorphism of $F^*/E^\perp$ onto $E^*$, where $E^\perp=\{g\in
F^*:g|_E=0\}$.
:::

:::{prf:proof}
By {prf:ref}`prop-operator-space-dual`(1) the matrix $f$ corresponds to a map $u_f\in CB(E,M_n)$ with $\|u_f\|_{\mathrm{cb}}=\|f\|$, and
$M_n=B(\mathbb{C}^n)$. Let $\hat u\colon F\to M_n$ be the extension of $u_f$ by {prf:ref}`thm-cb-extension`. By the same proposition $\hat
u=u_g$ for some $g\in M_n(F^*)$ with $\|g\|=\|\hat u\|_{\mathrm{cb}}=\|f\|$. As $\hat u$ extends $u_f$, we have $r_n(g)=f$.

For every $g\in M_n(F^*)$ the map $u_{r_n(g)}$ is the restriction of $u_g$ to $E$. So $\|r_n(g)\|\leq\|g\|$, and $r$ is a complete
contraction. Together with the first claim, $r_n$ maps the open unit ball of $M_n(F^*)$ onto the open unit ball of $M_n(E^*)$. The space
$E^\perp$ is closed in $F^*$, and it is the kernel of $r$. Let $q\colon F^*\to F^*/E^\perp$ be the quotient map, and let $\bar r\colon
F^*/E^\perp\to E^*$ be the linear bijection with $\bar rq=r$. For $g\in M_n(F^*)$ the norm of $q_n(g)$ is the infimum of the norms $\|g+h\|$
with $h\in M_n(E^\perp)$ ({prf:ref}`cor-quotient-operator-space`). The elements $g+h$ are the elements $g'\in M_n(F^*)$ with
$r_n(g')=r_n(g)$. The infimum of their norms is $\|r_n(g)\|$ by what we have proved. So $\bar r$ is a complete isometry.
:::

(sec-cb-factorisation)=
## The factorisation theorem

:::{prf:theorem} Wittstock–Haagerup–Paulsen factorisation theorem
:label: thm-cb-factorisation

Let $A$ be a C*-algebra, let $E$ be a linear subspace of $A$, let $H$ be a Hilbert space, and let $u\colon E\to B(H)$ be a linear map.

1. Let $K$ be a Hilbert space, let $\pi\colon A\to B(K)$ be a $*$-homomorphism, and let $V,W\colon H\to K$ be bounded operators with

   $$
     u(x)=V^*\pi(x)W\qquad\text{for all }x\in E.
   $$

   Then $u$ is completely bounded, and $\|u\|_{\mathrm{cb}}\leq\|V\|\,\|W\|$.
1. Let $u$ be completely bounded. Then there are $K$, $\pi$, $V$, and $W$ as in (1) such that

   $$
     V^*V=W^*W=\|u\|_{\mathrm{cb}}\,1.
   $$

   In particular, $\|u\|_{\mathrm{cb}}=\|V\|\,\|W\|$. If $A$ has a unit, then $\pi$ can be chosen unital.
:::

:::{prf:proof}
(1) Let $V_n,W_n\colon H^n\to K^n$ be the operators that apply $V$ and $W$ to every coordinate. Then $\|V_n\|=\|V\|$, $\|W_n\|=\|W\|$, and
$u_n(x)=V_n^*\pi_n(x)W_n$ for $x\in M_n(E)$. Since $\pi$ is a complete contraction ({prf:ref}`prop-homomorphisms-completely-contractive`),
$\|u_n(x)\|\leq\|V\|\,\|W\|\,\|x\|$.

(2) If $u=0$, let $K=\{0\}$, and let $\pi$, $V$, and $W$ be zero. Let $u\neq0$. Then $H\neq0$ and $A\neq0$. If the claim holds for
$\|u\|_{\mathrm{cb}}^{-1}u$, then it holds for $u$, because we can multiply $V$ and $W$ by $\|u\|_{\mathrm{cb}}^{1/2}$. So let
$\|u\|_{\mathrm{cb}}=1$.

First, let $A$ have a unit. Let $\Phi\colon M_2(A)\to B(H^2)$ be the unital completely positive map of {prf:ref}`lem-paulsen-system`(3). By
{prf:ref}`thm-stinespring` there are a Hilbert space $L$, a unital $*$-homomorphism $\sigma\colon M_2(A)\to B(L)$, and an isometry $T\colon
H^2\to L$ with $\Phi(z)=T^*\sigma(z)T$ for all $z\in M_2(A)$. Let $p=\sigma(e_{11}\otimes1)$ and $s=\sigma(e_{12}\otimes1)$. Then $p$ is a
projection, $ps=s$, and $s^*s=\sigma(e_{22}\otimes1)$. Let $K=pL$. For $a\in A$ the operator $\sigma(e_{11}\otimes a)$ commutes with $p$,
and

$$
\pi\colon A\to B(K),\qquad\pi(a)=\sigma(e_{11}\otimes a)|_K,
$$

is a unital $*$-homomorphism. With the isometries $\iota_1,\iota_2\colon H\to H^2$ onto the two coordinates let

$$
V=pT\iota_1\colon H\to K,\qquad W=sT\iota_2\colon H\to K.
$$

As $e_{12}\otimes a=(e_{11}\otimes1)(e_{11}\otimes a)(e_{12}\otimes1)$, we get

$$
V^*\pi(a)W=\iota_1^*T^*\,p\,\sigma(e_{11}\otimes a)\,s\,T\iota_2=\iota_1^*T^*\sigma(e_{12}\otimes a)T\iota_2=\iota_1^*\Phi(e_{12}\otimes a)\iota_2
$$

for all $a\in A$. For $x\in E$ we have $\Phi(e_{12}\otimes x)=\tilde u(e_{12}\otimes x)=e_{12}\otimes u(x)$, and so $V^*\pi(x)W=u(x)$. The
matrices $e_{11}\otimes1$ and $e_{22}\otimes1$ belong to $\mathcal{S}(E)$, and $\tilde u$ maps them to $e_{11}\otimes1$ and
$e_{22}\otimes1$. Hence

$$
\begin{aligned}
V^*V&=\iota_1^*T^*\sigma(e_{11}\otimes1)T\iota_1=\iota_1^*\Phi(e_{11}\otimes1)\iota_1=1,\\
W^*W&=\iota_2^*T^*\sigma(e_{22}\otimes1)T\iota_2=\iota_2^*\Phi(e_{22}\otimes1)\iota_2=1.
\end{aligned}
$$

If $A$ has no unit, then $A$ is a C*-subalgebra of its unitisation $\widetilde{A}$ ({prf:ref}`prop-unitisation`), and $E$ has the same
matrix norms in $A$ and in $\widetilde{A}$ ({prf:ref}`def-operator-space`). We apply the first case to $\widetilde{A}$ and restrict the
representation to $A$.
:::

If $V=W$, then $u$ is the restriction of a completely positive map of $A$ ({prf:ref}`ex-completely-positive`(1)). The next corollary says
that this is always so for complete contractions that preserve the unit.

:::{prf:corollary} Dilation of unital complete contractions
:label: cor-unital-contraction-dilation

Let $A$ be a C*-algebra with unit, let $E$ be a linear subspace of $A$ with $1\in E$, let $H$ be a Hilbert space, and let $u\colon E\to
B(H)$ be a linear map with $u(1)=1$ and $\|u\|_{\mathrm{cb}}\leq1$. Then there are a Hilbert space $K$, a unital $*$-homomorphism $\pi\colon
A\to B(K)$, and an isometry $V\colon H\to K$ with

$$
u(x)=V^*\pi(x)V\qquad\text{for all }x\in E.
$$

So $a\mapsto V^*\pi(a)V$ is a unital completely positive map $A\to B(H)$ that extends $u$.
:::

:::{prf:proof}
For $H=\{0\}$ we take $K=\{0\}$. Let $H\neq\{0\}$. Then $\|u\|_{\mathrm{cb}}\geq\|u(1)\|=1$, and so $\|u\|_{\mathrm{cb}}=1$. Let $\pi$, $V$,
and $W$ be as in {prf:ref}`thm-cb-factorisation`(2) with $\pi$ unital. Then $V^*V=W^*W=1$ and $V^*W=V^*\pi(1)W=u(1)=1$, and also
$W^*V=(V^*W)^*=1$. So

$$
(V-W)^*(V-W)=V^*V-V^*W-W^*V+W^*W=0,
$$

and $V=W$. The last claim follows from {prf:ref}`ex-completely-positive`(1).
:::

:::{prf:example} The transposition
:label: ex-transpose-factorisation

Let $n\geq1$, and let $\tau\colon M_n\to M_n=B(\mathbb{C}^n)$ be the transposition. Let $K$ be the direct sum of $n^2$ copies of
$\mathbb{C}^n$, indexed by the pairs $(i,j)$ with $1\leq i,j\leq n$. For $x\in M_n$ let $\pi(x)\in B(K)$ apply $x$ to every coordinate, and
let

$$
V,W\colon\mathbb{C}^n\to K,\qquad V\xi=(e_{ij}^*\xi)_{i,j},\qquad W\xi=(e_{ij}\xi)_{i,j}.
$$

Then $V^*\pi(x)W=\sum_{i,j}e_{ij}xe_{ij}=x^{\mathrm{t}}$, because $e_{ij}xe_{ij}=x_{ji}e_{ij}$. Moreover

$$
V^*V=\sum_{i,j}e_{ij}e_{ij}^*=n1,\qquad W^*W=\sum_{i,j}e_{ij}^*e_{ij}=n1.
$$

So $\|V\|\,\|W\|=n$. This is the completely bounded norm of $\tau$ ({prf:ref}`ex-transpose-cb-norm`). Hence $\pi$, $V$, and $W$ are a
factorisation as in {prf:ref}`thm-cb-factorisation`(2).
:::

(sec-cb-decomposition)=
## Decomposition into completely positive maps

Let $E$ be a linear subspace of a C*-algebra with $x^*\in E$ for all $x\in E$, and let $H$ be a Hilbert space. For a linear map $w\colon
E\to B(H)$ the map $w^\dagger\colon E\to B(H)$, $w^\dagger(x)=w(x^*)^*$, is linear. We call $w$ *self-adjoint* if $w^\dagger=w$, that is, if
$w(x^*)=w(x)^*$ for all $x\in E$. Then $w(x)$ is self-adjoint for every self-adjoint $x$, but in general not for every $x$. The next theorem
describes the self-adjoint completely bounded maps into $B(H)$ as differences of completely positive maps, and it gives their norm.

:::{prf:theorem} Wittstock's decomposition theorem
:label: thm-cb-decomposition

Let $A$ be a C*-algebra with unit, let $E$ be a linear subspace of $A$ with $x^*\in E$ for all $x\in E$, let $H$ be a Hilbert space, and let
$u\colon E\to B(H)$ be completely bounded.

1. There are a linear map $\hat u\colon A\to B(H)$ that extends $u$, with $\|\hat u\|_{\mathrm{cb}}=\|u\|_{\mathrm{cb}}$, and a completely
   positive map $\psi\colon A\to B(H)$ with $\psi(1)=\|u\|_{\mathrm{cb}}1$ such that the map

   $$
     \psi+\tfrac12\bigl(\zeta\hat u+\bar\zeta\hat u^\dagger\bigr)
   $$

   is completely positive for every $\zeta\in\mathbb{C}$ with $|\zeta|=1$. Here $\hat u^\dagger(a)=\hat u(a^*)^*$ for $a\in A$.
1. There are completely positive maps $u_1,u_2,u_3,u_4\colon A\to B(H)$ with $u=(u_1-u_2)+i(u_3-u_4)$ on $E$ and

   $$
     u_1+u_2=u_3+u_4,\qquad u_1(1)+u_2(1)=\|u\|_{\mathrm{cb}}1.
   $$

   If $u(x^*)=u(x)^*$ for all $x\in E$, then they can be chosen such that moreover $u=u_1-u_2$ on $E$.
1. If $u_1,u_2\colon A\to B(H)$ are completely positive, then the restriction of $u_1-u_2$ to $E$ satisfies

   $$
     \|(u_1-u_2)|_E\|_{\mathrm{cb}}\leq\|u_1+u_2\|.
   $$

   So if $u(x^*)=u(x)^*$ for all $x\in E$, then $\|u\|_{\mathrm{cb}}$ is the smallest value of $\|u_1+u_2\|$ for completely positive maps
   $u_1,u_2\colon A\to B(H)$ with $u=u_1-u_2$ on $E$.
:::

:::{prf:proof}
(1) Let $\pi$, $V$, and $W$ be as in {prf:ref}`thm-cb-factorisation`(2) with $\pi$ unital, and let

$$
\hat u(a)=V^*\pi(a)W,\qquad\psi(a)=\tfrac12\bigl(V^*\pi(a)V+W^*\pi(a)W\bigr)\qquad(a\in A).
$$

Then $\hat u$ extends $u$, and $\|\hat u\|_{\mathrm{cb}}\leq\|V\|\,\|W\|=\|u\|_{\mathrm{cb}}$ by {prf:ref}`thm-cb-factorisation`(1). So the
two norms are equal. Also $\hat u^\dagger(a)=(V^*\pi(a^*)W)^*=W^*\pi(a)V$. The map $\psi$ is completely positive
({prf:ref}`ex-completely-positive`(1) and {prf:ref}`cor-positive-cone`), and $\psi(1)=\frac12(V^*V+W^*W)=\|u\|_{\mathrm{cb}}1$. For
$|\zeta|=1$ we have

$$
\tfrac12(V+\zeta W)^*\pi(a)(V+\zeta W)=\psi(a)+\tfrac12\bigl(\zeta\hat u(a)+\bar\zeta\hat u^\dagger(a)\bigr),
$$

and the left side is a completely positive map of $a$.

(2) Let $\psi_\zeta$ be the map in (1) that belongs to $\zeta$. We put $u_1=\frac12\psi_1$, $u_2=\frac12\psi_{-1}$, $u_3=\frac12\psi_{-i}$,
and $u_4=\frac12\psi_i$. Then $u_1+u_2=\psi=u_3+u_4$. Moreover $u_1-u_2=\frac12(\hat u+\hat u^\dagger)$ and $u_3-u_4=\frac1{2i}(\hat u-\hat
u^\dagger)$. So $(u_1-u_2)+i(u_3-u_4)=\hat u$. If $u(x^*)=u(x)^*$ for all $x\in E$, then $\hat u^\dagger(x)=u(x^*)^*=u(x)$ for $x\in E$, and
so $u_1-u_2=u$ on $E$.

(3) By {prf:ref}`thm-stinespring` there are unital $*$-homomorphisms $\pi_j\colon A\to B(K_j)$ and bounded operators $V_j\colon H\to K_j$
with $u_j(a)=V_j^*\pi_j(a)V_j$ for $j=1,2$. Let $K=K_1\oplus K_2$ and $\pi(a)=\pi_1(a)\oplus\pi_2(a)$, and let $V\xi=(V_1\xi,V_2\xi)$ and
$V'\xi=(V_1\xi,-V_2\xi)$ for $\xi\in H$. Then $V^*\pi(a)V'=u_1(a)-u_2(a)$ and

$$
V^*V=V'^*V'=V_1^*V_1+V_2^*V_2=u_1(1)+u_2(1).
$$

So $\|V\|\,\|V'\|=\|u_1(1)+u_2(1)\|=\|u_1+u_2\|$ by {prf:ref}`thm-completely-positive-cb-norm`, and the inequality follows from
{prf:ref}`thm-cb-factorisation`(1). Let $u(x^*)=u(x)^*$ for all $x\in E$. The inequality shows that $\|u\|_{\mathrm{cb}}\leq\|u_1+u_2\|$ for
all completely positive maps $u_1$ and $u_2$ with $u=u_1-u_2$ on $E$. For the maps in (2) we have
$\|u_1+u_2\|=\|u_1(1)+u_2(1)\|=\|u\|_{\mathrm{cb}}$, and this is also true for $H=\{0\}$.
:::

For the transposition $\tau$ of $M_n$ and the factorisation in {prf:ref}`ex-transpose-factorisation` we get
$V^*\pi(x)V=\sum_{i,j}e_{ij}xe_{ji}=\mathrm{Tr}(x)1$ and $W^*\pi(x)W=\sum_{i,j}e_{ji}xe_{ij}=\mathrm{Tr}(x)1$, where $\mathrm{Tr}$ is the
sum of the diagonal entries. So

$$
\tau=u_1-u_2,\qquad u_1(x)=\tfrac12\bigl(\mathrm{Tr}(x)1+x^{\mathrm{t}}\bigr),\qquad u_2(x)=\tfrac12\bigl(\mathrm{Tr}(x)1-x^{\mathrm{t}}\bigr),
$$

with completely positive maps $u_1$ and $u_2$, and $\|u_1+u_2\|=\|n1\|=n=\|\tau\|_{\mathrm{cb}}$.

(sec-almost-completely-contractive)=
## Maps that are almost completely contractive

A unital completely bounded map $u$ of an operator system into a C*-algebra with unit $1\neq0$ satisfies
$\|u\|_{\mathrm{cb}}\geq\|u(1)\|=1$, and it is completely positive if and only if $\|u\|_{\mathrm{cb}}=1$
({prf:ref}`prop-unital-complete-contraction`). The next lemma is a quantitative form of this statement. The nuclear C*-algebras are those of
{prf:ref}`def-nuclear`.

:::{prf:lemma} Completely positive perturbation
:label: lem-perturbation-ucp

Let $B$ be a C*-algebra with unit, let $S\subseteq B$ be an operator system, let $D\neq0$ be a C*-algebra with unit, and let $u\colon S\to
D$ be a linear map with $u(1)=1$ and $u(x^*)=u(x)^*$ for all $x\in S$. Let $\delta\geq0$ with $\|u\|_{\mathrm{cb}}\leq1+\delta$.

1. If $D=B(H)$ for a Hilbert space $H$, then there is a unital completely positive map $v\colon B\to D$ with
   $\|v|_S-u\|_{\mathrm{cb}}\leq\delta$.
1. If $D$ is nuclear, then for every finite set $Y\subseteq\{x\in S:\|x\|\leq1\}$ and every $\gamma>0$ there is a unital completely positive
   map $v\colon B\to D$ with $\|v(x)-u(x)\|\leq\delta+\gamma$ for all $x\in Y$.
1. If $D$ is nuclear and $S$ has finite dimension, then for every $\gamma>0$ there is a unital completely positive map $v\colon B\to D$ with
   $\|v|_S-u\|_{\mathrm{cb}}\leq\delta+\gamma$.
:::

:::{prf:proof}
(1) Let $c=\|u\|_{\mathrm{cb}}$. As $D\neq0$, we have $c\geq\|u(1)\|=1$. Let $s=\frac12(c-1)$, so that $0\leq s\leq\frac12\delta$. By
{prf:ref}`thm-cb-decomposition`(2) there are completely positive maps $u_1,u_2\colon B\to B(H)$ with $u=u_1-u_2$ on $S$ and
$u_1(1)+u_2(1)=c1$. Since $1\in S$, also $u_1(1)-u_2(1)=u(1)=1$. Hence

$$
u_1(1)=(1+s)1,\qquad u_2(1)=s1.
$$

So $v=(1+s)^{-1}u_1$ is a unital completely positive map. On $S$ we have

$$
(1+s)(v-u)=u_1-u-su=u_2-su.
$$

As $\|u_2\|_{\mathrm{cb}}=\|u_2(1)\|=s$ ({prf:ref}`thm-completely-positive-cb-norm`), we get

$$
\|v|_S-u\|_{\mathrm{cb}}\leq\frac{s+sc}{1+s}=\frac{s(2+2s)}{1+s}=2s=c-1\leq\delta.
$$

(2) By {prf:ref}`cor-nuclear-unital-cpap` there are $k\geq1$ and unital completely positive maps $\alpha\colon D\to M_k$ and $\beta\colon
M_k\to D$ with $\|\beta(\alpha(y))-y\|\leq\gamma$ for all $y\in u(Y)$. The map $\alpha u\colon S\to M_k=B(\mathbb{C}^k)$ is unital. It
satisfies $\alpha(u(x^*))=\alpha(u(x))^*$, because $\alpha$ preserves adjoints ({prf:ref}`prop-operator-system-order`(1)). As
$\|\alpha\|_{\mathrm{cb}}=1$, we have $\|\alpha u\|_{\mathrm{cb}}\leq1+\delta$. By (1) there is a unital completely positive map $v_0\colon
B\to M_k$ with $\|v_0|_S-\alpha u\|_{\mathrm{cb}}\leq\delta$. Let $v=\beta v_0$. This is a unital completely positive map $B\to D$, and on
$S$

$$
v-u=\beta(v_0-\alpha u)+(\beta\alpha u-u).
$$ (eq-perturbation-nuclear)

As $\|\beta\|_{\mathrm{cb}}=1$, the completely bounded norm of the first summand on $S$ is at most $\delta$. For $x\in Y$ the value of the
second summand at $x$ has norm at most $\gamma$. So $\|v(x)-u(x)\|\leq\delta+\gamma$.

(3) Let $e_1,\dots,e_d$ be a basis of $S$ with the coordinate functionals $e_1^*,\dots,e_d^*$, which are bounded. We choose $\alpha$ and
$\beta$ as in (2), but with $\|\beta(\alpha(y))-y\|\leq\gamma\bigl(\sum_i\|e_i^*\|\bigr)^{-1}$ for all $y\in\{u(e_1),\dots,u(e_d)\}$, and we
define $v_0$ and $v$ as in (2). By {prf:ref}`prop-finite-dimensional-cb` the completely bounded norm of the map $\beta\alpha u-u$ on $S$ is
at most $\sum_i\|e_i^*\|\,\|\beta(\alpha(u(e_i)))-u(e_i)\|\leq\gamma$. So {eq}`eq-perturbation-nuclear` gives the claim.
:::

The bounds in (1) and (3) concern all matrices over $S$ at once, and they do not depend on the dimension of $S$. A unital complete
contraction $u$ of $S$ into $B(H)$, with $H\neq0$, is completely positive, and so it satisfies $u(x^*)=u(x)^*$
({prf:ref}`prop-unital-complete-contraction`(2) and {prf:ref}`prop-operator-system-order`(1)). For $\delta=0$ part (1) says that such a map
extends to a unital completely positive map on $B$, as in {prf:ref}`cor-unital-contraction-dilation`. The next example shows that the bound
$\delta$ in (1) cannot be replaced by a smaller number.

:::{prf:example} The estimate is attained
:label: ex-perturbation-ucp-optimal

Let $\delta\geq0$, let $B=S=\mathbb{C}^2$ with the maximum norm and the basis $e_1=(1,0)$ and $e_2=(0,1)$, and let
$u\colon\mathbb{C}^2\to\mathbb{C}$ be the linear functional with $u(e_1)=1+\frac{\delta}{2}$ and $u(e_2)=-\frac{\delta}{2}$. Then $u(1)=1$
and $u(x^*)=\overline{u(x)}$, and

$$
\|u\|_{\mathrm{cb}}=\|u\|=1+\tfrac{\delta}{2}+\tfrac{\delta}{2}=1+\delta
$$

by {prf:ref}`prop-cb-functional`(1). A unital completely positive map $v\colon\mathbb{C}^2\to\mathbb{C}$ has $v(e_1)=t$ and $v(e_2)=1-t$ for
some $t\in[0,1]$. For $x=(1,-1)$ we have $\|x\|=1$ and

$$
u(x)-v(x)=1+\delta-(2t-1)=\delta+2(1-t)\geq\delta.
$$

So no such map $v$ has a distance smaller than $\delta$ from $u$, and $t=1$ gives the distance $\delta$.
:::

% history

Stinespring described the completely positive maps of a C*-algebra through representations in 1955 {cite:p}`Stinespring1955`, and Arveson
proved in 1969 that completely positive maps extend from operator systems {cite:p}`Arveson1969`. The proofs on this page reduce the theorems
on completely bounded maps to these two results, whose history is on [](#sec-completely-positive).

According to Haagerup, Wittstock proved in 1979 that a completely bounded map $T$ of a C*-algebra into an injective C*-algebra with
$T(x^*)=T(x)^*$ is a difference $T_1-T_2$ of completely positive maps with $\|T_1+T_2\|\leq\|T\|_{\mathrm{cb}}$ (p. 170 of
{cite}`Haagerup1985Injectivity`). Wittstock published this decomposition in 1981 {cite:p}`Wittstock1981` and the extension theorem in 1984
{cite:p}`Wittstock1984`. Paulsen reports this, and that Wittstock's proofs use a form of the Hahn–Banach theorem for set-valued maps into
$B(H)$ (Chapter 8, Notes, p. 114 of {cite}`Paulsen2002`).

As Haagerup writes, Paulsen found a simpler proof of the decomposition, which rests on Arveson's extension theorem (p. 170 of
{cite}`Haagerup1985Injectivity`). As Paulsen reports in his book, the proofs through matrices of size two with the given map off the
diagonal are in two papers of his of 1982 and 1984 {cite:p}`Paulsen1982,Paulsen1984` (Chapter 8, Notes, p. 114 of {cite}`Paulsen2002`). He
says there that {prf:ref}`thm-cb-factorisation` appeared first in the second of these papers and in an unpublished preprint of Haagerup. He
adds that the preprint, his paper of 1984, and that of Wittstock on the extension were obtained independently within about six months, and
that Wittstock had his proofs first (Chapter 8, Notes, pp. 114–115 of {cite}`Paulsen2002`). Pisier also credits the factorisation and the
extension to independent works of these three authors (Chapter 1, p. 23 of {cite}`Pisier2003`).

Haagerup studied the converse of the decomposition theorem in 1985. He showed that a von Neumann algebra $N$ is injective if and only if
every completely bounded map $N\to N$ is a linear combination of completely positive maps. In the same paper he introduced a norm on the
linear combinations of completely positive maps. For maps with $T(x^*)=T(x)^*$ it is the infimum of the numbers $\|T_1+T_2\|$, and he showed
that it is never smaller than the completely bounded norm (pp. 171–173 of {cite}`Haagerup1985Injectivity`). For $E=A$ this is the inequality
in {prf:ref}`thm-cb-decomposition`(3).

The proofs of {prf:ref}`lem-paulsen-system` and of the three theorems follow the books of Paulsen (Chapter 8 of {cite}`Paulsen2002`) and
Pisier (Sections 1.3 and 1.6 of {cite}`Pisier2020`). {prf:ref}`thm-cb-factorisation` is also in a survey of Pisier (Theorem 13.3, p. 281 of
{cite}`Pisier2012`). That $V$ and $W$ can be isometries if $\|u\|_{\mathrm{cb}}=1$ is in Paulsen's book for maps that are defined on all of
$A$ (Theorem 8.4, p. 102 of {cite}`Paulsen2002`). The corollaries on the range, on the dual of a subspace, and on unital complete
contractions are in the books of Pisier (Corollary 1.8 and Proposition 2.4.2, pp. 24 and 42 of {cite}`Pisier2003`) (Proposition 1.46, pp.
31–32 of {cite}`Pisier2020`).

Effros and Haagerup compared unital maps with completely positive ones in 1985 {cite:p}`EffrosHaagerup1985`. In the version that Pisier
gives of their result, $S$ has the dimension $n$, the range is an arbitrary C*-algebra with unit, $0<\delta<\frac1{2n}$, and the distance is
at most $8n\delta$ (Theorem 2.28, pp. 59–61 of {cite}`Pisier2020`). For maps of a whole C*-algebra into $B(H)$ Pisier credits the bound
$\delta$ of {prf:ref}`lem-perturbation-ucp`(1) to Kirchberg (Lemma 2.29, p. 61 of {cite}`Pisier2020`). The map $\frac12(V^*\pi V+W^*\pi W)$
of the proof there is completely positive and has the right distance, but it is unital only if $V=W$. The passage to a unital map with the
same bound is in a preprint of Lupini from 2026, which has not been refereed (Lemma 2.2 of {cite}`LupiniOperatorPlanes2026`). There $S$ has
finite dimension, the range is the Cuntz algebra $\mathcal{O}_\infty$, the estimate is that of {prf:ref}`lem-perturbation-ucp`(2), and the
unit is corrected with a state of $B$. The proof given here takes $V$ and $W$ as multiples of isometries, and then no correction is needed.

% formalisation-note

No declarations for the results of this page were found in Mathlib or in the library Tau Ceti. Tau Ceti has completely bounded maps between
C*-algebras, in files by the Tau Ceti contributors in the folder `TauCeti/Analysis/CStarAlgebra/CompletelyBounded`, and Stinespring's
theorem ([](#sec-completely-positive)). The code does not cover completely bounded maps on subspaces of C*-algebras, the extension theorems
for completely positive and for completely bounded maps, and the factorisation of completely bounded maps.
