(sec-unbounded-operators)=
# Unbounded operators on Hilbert spaces

A partially defined operator from a vector space $X$ to a vector space $Y$ is a
linear map from a subspace of $X$, its domain, to $Y$. Such operators are often
called unbounded operators, since they need not be bounded. They are handled
through their graphs, which are subspaces of $X\times Y$
({prf:ref}`def-partially-defined-operator` and
{prf:ref}`prop-partially-defined-graph`), and they are ordered by
extension ({prf:ref}`prop-extension-order`); an injective one has an
inverse ({prf:ref}`def-partially-defined-inverse`). Between normed spaces,
such an operator is closed if its graph is closed, and closable if the closure of its
graph is again a graph, the graph of its closure
({prf:ref}`def-closed-operator`). The closure of a closable operator is its
smallest closed extension ({prf:ref}`prop-operator-closure`), its domain is a core
of the closure ({prf:ref}`def-core` and {prf:ref}`prop-closure-core`),
and an injective operator is closed if and only if its inverse is; if it is closable, its
inverse is closable exactly when its closure is injective
({prf:ref}`prop-inverse-closed`). Between Hilbert spaces, a densely defined
one $T$ has an adjoint $T^*$, the largest formal adjoint of $T$
({prf:ref}`def-formal-adjoint` and {prf:ref}`def-unbounded-adjoint` and
{prf:ref}`prop-unbounded-adjoint`). The graph of $T^*$ is an orthogonal
complement, so $T^*$ is closed ({prf:ref}`thm-unbounded-adjoint-closed`). The
page then treats symmetric and self-adjoint operators
({prf:ref}`def-unbounded-self-adjoint` and
{prf:ref}`prop-symmetric-operators`). For the restriction of a bounded
operator to a dense subspace the adjoint is the Hilbert space adjoint of the
bounded operator, and a bounded operator is self-adjoint in the sense of this page
exactly when it is self-adjoint as a bounded operator
({prf:ref}`prop-unbounded-adjoint-bounded`); self-adjoint operators are
closed ({prf:ref}`prop-self-adjoint-closed`).

On this page the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and
inner products are linear in the first variable and conjugate linear in the second
({prf:ref}`def-hilbert-space`). An *operator*, as everywhere in this
area, is a bounded linear map defined on the whole space, and $B(H,K)$ is the space
of operators from $H$ to $K$; a partially defined operator need not be bounded and
need not be defined on the whole space. For vector spaces $X$ and $Y$, $X\times Y$
is the vector space of pairs $(x,y)$ with $x\in X$ and $y\in Y$. For a subset $A$ of
a normed space or of a product of normed spaces, $\overline{A}$ is its closure.

(sec-operator-graphs)=
## Partially defined operators and their graphs

:::{prf:definition} Partially defined operator
:label: def-partially-defined-operator

Let $X$ and $Y$ be vector spaces over $\mathbb{F}$. A *partially defined
operator* $T$ from $X$ to $Y$ is a pair of a subspace $D(T)$ of $X$, the
*domain* of $T$, and a linear map $T\colon D(T)\to Y$; two partially defined
operators are equal if they have the same domain and the same values on it. The
*graph*, the *range*, and the *kernel* of $T$ are
$$
\begin{aligned}
G(T)&=\{(x,Tx):x\in D(T)\}\subseteq X\times Y,\\
\operatorname{ran}T&=\{Tx:x\in D(T)\},\\
\ker T&=\{x\in D(T):Tx=0\},
\end{aligned}
$$
and $T$ is injective if and only if $\ker T=\{0\}$. A partially defined operator
$S$ from $X$ to $Y$ is an *extension* of $T$, written $T\subseteq S$, if
$D(T)\subseteq D(S)$ and $Sx=Tx$ for all $x\in D(T)$. For a
subspace $D$ of $X$, the *restriction* $T|_D$ is the partially defined operator
with domain $D\cap D(T)$ and values $T|_Dx=Tx$. A linear map $A\colon X\to Y$ is
regarded as the partially defined operator with domain $X$, said to be
*everywhere defined*, so that $A|_D$ has domain $D$. A partially defined
operator from $X$ to $X$ is a partially defined operator *on* $X$. When $X$ is
a normed space, $T$ is *densely defined* if $D(T)$ is dense in $X$.
:::

:::{prf:proposition} Graphs
:label: prop-partially-defined-graph

Let $X$ and $Y$ be vector spaces over $\mathbb{F}$, and let $T$ and $S$ be partially
defined operators from $X$ to $Y$.

1. $G(T)$ is a subspace of $X\times Y$. Its image under the projection
   $(x,y)\mapsto x$ is $D(T)$, its image under the projection $(x,y)\mapsto y$ is
   $\operatorname{ran}T$, and if $(0,y)\in G(T)$, then $y=0$.
1. A subspace $G$ of $X\times Y$ is the graph of a partially defined operator
   from $X$ to $Y$ if and only if $(0,y)\in G$ implies $y=0$. In this case exactly one
   partially defined operator has graph $G$: its domain is
   $\{x\in X:(x,y)\in G\text{ for some }y\in Y\}$, it sends $x$ to the unique $y$
   with $(x,y)\in G$, and its range is $\{y\in Y:(x,y)\in G\text{ for some }x\in X\}$.
1. $T\subseteq S$ if and only if $G(T)\subseteq G(S)$. In particular, $T=S$ if
   and only if $G(T)=G(S)$.
:::

:::{prf:proof}
(1) $G(T)$ is the image of the linear map $D(T)\to X\times Y$, $x\mapsto(x,Tx)$, so
it is a subspace, and its images under the two projections are $D(T)$ and
$T(D(T))=\operatorname{ran}T$. If $(0,y)\in G(T)$, then $y=T0=0$.

(2) The condition is necessary by (1). Conversely, suppose that $(0,y)\in G$
implies $y=0$, and let $D$ be the image of $G$ under the projection to $X$, a
subspace of $X$. If $(x,y)$ and $(x,y')$ lie in $G$, then so does $(0,y-y')$, and
$y=y'$. So for every $x\in D$ there is exactly one $Ax\in Y$ with $(x,Ax)\in G$. For
$x,x'\in D$ and $\lambda\in\mathbb{F}$ the pair $(x+\lambda x',Ax+\lambda Ax')$
lies in $G$, so $A(x+\lambda x')=Ax+\lambda Ax'$. Thus $A$ is a partially defined
operator with domain $D$ and graph $G$, and its range is the image of $G$ under the
projection to $Y$. If $R$ is a partially defined operator with graph $G$, then
$D(R)=D$ by (1), and for $x\in D$ the value $Rx$ is the unique $y$ with
$(x,y)\in G$, that is, $Ax$; so $R=A$.

(3) If $T\subseteq S$ and $x\in D(T)$, then $(x,Tx)=(x,Sx)\in G(S)$. Conversely,
suppose that $G(T)\subseteq G(S)$ and let $x\in D(T)$. Then $(x,Tx)\in G(S)$, so
$(x,Tx)=(u,Su)$ for some $u\in D(S)$; hence $x=u\in D(S)$ and $Tx=Sx$. So
$T\subseteq S$. Finally, $T=S$ if and only if $T\subseteq S$ and $S\subseteq T$,
that is, if and only if $G(T)=G(S)$.
:::

:::{prf:proposition} The extension order
:label: prop-extension-order

Let $X$ and $Y$ be vector spaces over $\mathbb{F}$.

1. Extension is a partial order on the set of partially defined operators from
   $X$ to $Y$. Its least element is the operator $0$ with domain $\{0\}$.
1. Any two partially defined operators $T$ and $S$ from $X$ to $Y$ have a
   greatest lower bound $T\wedge S$ for this order: the restriction of $T$ to the
   subspace $\{x\in D(T)\cap D(S):Tx=Sx\}$.
1. Let $T$ and $S$ be partially defined operators from $X$ to $Y$ with $Tx=Sx$
   for all $x\in D(T)\cap D(S)$. They have a least upper bound $T\vee S$ for this
   order, with domain $D(T)+D(S)$ and values $(T\vee S)(x+x')=Tx+Sx'$ for $x\in D(T)$
   and $x'\in D(S)$. It is the only common extension of $T$ and $S$ with domain
   $D(T)+D(S)$.
1. Let $(T_i)_{i\in I}$ be a nonempty family of partially defined operators from
   $X$ to $Y$ that is directed: for all $i,j\in I$ there is $k\in I$ with
   $T_i\subseteq T_k$ and $T_j\subseteq T_k$. The family has a least upper bound $T$
   for this order, with domain $D(T)=\bigcup_{i\in I}D(T_i)$ and values $Tx=T_ix$ for
   $x\in D(T_i)$.
:::

:::{prf:proof}
(1) Extension is reflexive and transitive by its definition. If $T\subseteq S$ and
$S\subseteq T$, then $D(T)=D(S)$ and $Tx=Sx$ on this domain, so $T=S$. Every $T$
extends the operator $0$ with domain $\{0\}$, as $T0=0$.

(2) As $T$ and $S$ are linear, $D=\{x\in D(T)\cap D(S):Tx=Sx\}$ is a subspace. Let
$R=T|_D$. Then $R\subseteq T$, and $R\subseteq S$ since $Rx=Tx=Sx$ for $x\in D$.
If $U\subseteq T$ and $U\subseteq S$, then every $x\in D(U)$ lies in
$D(T)\cap D(S)$ with $Tx=Ux=Sx$, so $D(U)\subseteq D$ and $Ux=Rx$: $U\subseteq R$.

(3) If $x+x'=u+u'$ with $x,u\in D(T)$ and $x',u'\in D(S)$, then
$x-u=u'-x'\in D(T)\cap D(S)$, so $T(x-u)=S(u'-x')$, that is, $Tx+Sx'=Tu+Su'$. So
$R(x+x')=Tx+Sx'$ defines a map $R$ on $D(T)+D(S)$, which is linear as $T$ and $S$
are. Taking $x'=0$, and then $x=0$, shows that $T\subseteq R$ and $S\subseteq R$.
If $U$ is a common extension of $T$ and $S$, then for $x\in D(T)$ and $x'\in D(S)$
we have $x+x'\in D(U)$ and $U(x+x')=Ux+Ux'=Tx+Sx'=R(x+x')$, so $R\subseteq U$;
if moreover $D(U)=D(T)+D(S)$, then $U=R$.

(4) Let $D=\bigcup_{i\in I}D(T_i)$. If $x\in D(T_i)$ and $x'\in D(T_j)$, choose $k$
with $T_i\subseteq T_k$ and $T_j\subseteq T_k$; then $x,x'\in D(T_k)$, so
$x+\lambda x'\in D(T_k)\subseteq D$ for $\lambda\in\mathbb{F}$, and
$T_ix=T_kx$, $T_jx'=T_kx'$. Hence $D$ is a subspace (it contains $0$, as $I$ is
nonempty); $Tx=T_ix$ for $x\in D(T_i)$ is well defined, since for
$x\in D(T_i)\cap D(T_j)$ both $T_ix$ and $T_jx$ equal $T_kx$; and $T$ is linear,
since $T(x+\lambda x')=T_k(x+\lambda x')=T_kx+\lambda T_kx'=Tx+\lambda Tx'$. By
construction $T_i\subseteq T$ for every $i$. If $U$ extends every $T_i$, then
$D\subseteq D(U)$ and $Ux=T_ix=Tx$ for $x\in D(T_i)$, so $T\subseteq U$.
:::

:::{prf:definition} Inverse
:label: def-partially-defined-inverse

Let $X$ and $Y$ be vector spaces over $\mathbb{F}$ and $T$ an injective partially
defined operator from $X$ to $Y$. The *inverse* $T^{-1}$ of $T$ is the
partially defined operator from $Y$ to $X$ with domain $D(T^{-1})=\operatorname{ran}T$
that sends $Tx$ to $x$, for $x\in D(T)$; it is well defined and linear because $T$
is injective and linear. Its graph is $G(T^{-1})=\{(y,x):(x,y)\in G(T)\}$, its
range is $D(T)$, and it is injective.
:::

(sec-closed-operators)=
## Closed operators and closures

:::{prf:definition} Closed and closable operators, closure
:label: def-closed-operator

Let $X$ and $Y$ be normed spaces over $\mathbb{F}$, and give $X\times Y$ the product
topology, which is the topology of the norm $\|(x,y)\|=\max\{\|x\|,\|y\|\}$. A
partially defined operator $T$ from $X$ to $Y$ is *closed* if its graph $G(T)$
is closed in $X\times Y$; since $X\times Y$ is a metric space, this means that
whenever $x_n\in D(T)$, $x_n\to x$ in $X$, and $Tx_n\to y$ in $Y$, then $x\in D(T)$
and $Tx=y$. It is *closable* if the closure $\overline{G(T)}$ of its graph is
the graph of a partially defined operator from $X$ to $Y$. This operator is unique
by {prf:ref}`prop-partially-defined-graph`(3); it is the *closure*
$\overline{T}$ of $T$, so that $G(\overline{T})=\overline{G(T)}$. Compare the closed
graph theorem ({prf:ref}`thm-closed-graph`), by which a closed linear map
defined on the whole of a Banach space $X$, with values in a Banach space $Y$, is
bounded.
:::

:::{prf:proposition} Closable operators and closures
:label: prop-operator-closure

Let $X$ and $Y$ be normed spaces over $\mathbb{F}$, and let $T$ and $S$ be partially
defined operators from $X$ to $Y$.

1. $T$ is closable if and only if $(0,y)\in\overline{G(T)}$ implies $y=0$, that
   is, if and only if $x_n\in D(T)$, $x_n\to0$, and $Tx_n\to y$ imply $y=0$.
1. If $T$ is closed, then $T$ is closable and $\overline{T}=T$.
1. If $T$ is closable, then $T\subseteq\overline{T}$, the closure $\overline{T}$
   is closed, and $\overline{T}\subseteq R$ for every closed extension $R$ of $T$:
   the closure is the smallest closed extension of $T$.
1. If $S$ is closable and $T\subseteq S$, then $T$ is closable and
   $\overline{T}\subseteq\overline{S}$.
1. $T$ is closable if and only if it has a closed extension.
:::

:::{prf:proof}
The closure $\overline{V}$ of a subspace $V$ of $X\times Y$ is a subspace: if
$v_n\to v$ and $w_n\to w$ with $v_n,w_n\in V$, and $\lambda\in\mathbb{F}$, then
$v_n+\lambda w_n\in V$ and $v_n+\lambda w_n\to v+\lambda w$.

(1) By the remark, $\overline{G(T)}$ is a subspace of $X\times Y$, so by
{prf:ref}`prop-partially-defined-graph`(2) it is the graph of a partially
defined operator if and only if $(0,y)\in\overline{G(T)}$ implies $y=0$. A point
$(0,y)$ lies in $\overline{G(T)}$ if and only if it is the limit of a sequence
$(x_n,Tx_n)$ with $x_n\in D(T)$, that is, $x_n\to0$ and $Tx_n\to y$.

(2) If $G(T)$ is closed, then $\overline{G(T)}=G(T)$ is the graph of $T$, so $T$ is
closable and $\overline{T}=T$.

(3) $G(T)\subseteq\overline{G(T)}=G(\overline{T})$, so $T\subseteq\overline{T}$ by
{prf:ref}`prop-partially-defined-graph`(3), and $G(\overline{T})$ is closed,
so $\overline{T}$ is closed. If $R$ is a closed extension of $T$, then
$G(T)\subseteq G(R)$ by {prf:ref}`prop-partially-defined-graph`(3), and
$G(R)$ is closed, so $G(\overline{T})=\overline{G(T)}\subseteq G(R)$ and
$\overline{T}\subseteq R$.

(4) By {prf:ref}`prop-partially-defined-graph`(3), $G(T)\subseteq G(S)$, so
$\overline{G(T)}\subseteq\overline{G(S)}=G(\overline{S})$. If
$(0,y)\in\overline{G(T)}$, then $(0,y)\in G(\overline{S})$ and $y=0$ by
{prf:ref}`prop-partially-defined-graph`(1). So $T$ is closable by (1), and
$G(\overline{T})\subseteq G(\overline{S})$ gives $\overline{T}\subseteq\overline{S}$.

(5) If $T$ is closable, $\overline{T}$ is a closed extension of $T$ by (3). If $R$
is a closed extension of $T$, then $R$ is closable by (2), and $T$ is closable by
(4).
:::

:::{prf:definition} Core
:label: def-core

Let $X$ and $Y$ be normed spaces over $\mathbb{F}$ and $T$ a closed partially defined
operator from $X$ to $Y$. A subspace $D$ of $D(T)$ is a *core* of $T$ if the
restriction $T|_D$ is closable and $\overline{T|_D}=T$, that is, if
$\overline{G(T|_D)}=G(T)$; as $G(T)$ is closed and contains $G(T|_D)$, this holds
if and only if $G(T|_D)$ is dense in $G(T)$.
:::

:::{prf:proposition} The domain is a core of the closure
:label: prop-closure-core

Let $X$ and $Y$ be normed spaces over $\mathbb{F}$ and $T$ a closable partially
defined operator from $X$ to $Y$. The domain $D(T)$ is a core of the closure
$\overline{T}$.
:::

:::{prf:proof}
By {prf:ref}`prop-operator-closure`(3), $\overline{T}$ is closed and
$T\subseteq\overline{T}$. So $D(T)\subseteq D(\overline{T})$, and the restriction
$\overline{T}|_{D(T)}$ has domain $D(T)$ and values $\overline{T}x=Tx$: it is $T$.
As $T$ is closable, $\overline{T}|_{D(T)}=T$ is closable with closure
$\overline{T}$.
:::

:::{prf:proposition} Inverses of closed operators
:label: prop-inverse-closed

Let $X$ and $Y$ be normed spaces over $\mathbb{F}$ and $T$ an injective partially
defined operator from $X$ to $Y$.

1. $T^{-1}$ is closed if and only if $T$ is closed.
1. Suppose that $T$ is closable. Then $T^{-1}$ is closable if and only if
   $\overline{T}$ is injective, and in this case $\overline{T^{-1}}=(\overline{T})^{-1}$.
:::

:::{prf:proof}
The map $\sigma\colon X\times Y\to Y\times X$, $\sigma(x,y)=(y,x)$, is a linear
bijection that preserves the norms $\max\{\|x\|,\|y\|\}$, so it is a homeomorphism;
hence it maps closed sets onto closed sets, and
$\sigma(\overline{A})=\overline{\sigma(A)}$ for $A\subseteq X\times Y$. By
{prf:ref}`def-partially-defined-inverse`, $\sigma(G(T))=G(T^{-1})$.

(1) $G(T^{-1})=\sigma(G(T))$ is closed if and only if $G(T)$ is closed.

(2) Here $\overline{G(T^{-1})}=\sigma(\overline{G(T)})=\sigma(G(\overline{T}))$. If
$\overline{T}$ is injective, then $\sigma(G(\overline{T}))=G((\overline{T})^{-1})$,
so $T^{-1}$ is closable and $\overline{T^{-1}}=(\overline{T})^{-1}$. Conversely, if
$T^{-1}$ is closable, then $\sigma(G(\overline{T}))=G(\overline{T^{-1}})$ is a
graph. If $\overline{T}x=0$, then $(x,0)\in G(\overline{T})$, so
$(0,x)\in G(\overline{T^{-1}})$, and $x=0$ by
{prf:ref}`prop-partially-defined-graph`(1). So $\overline{T}$ is injective.
:::

(sec-unbounded-adjoint)=
## The adjoint

:::{prf:definition} Formal adjoint
:label: def-formal-adjoint

Let $H$ and $K$ be inner product spaces over $\mathbb{F}$, $T$ a partially defined
operator from $H$ to $K$, and $S$ a partially defined operator from $K$ to $H$. The
operator $S$ is a *formal adjoint* of $T$ if
$\langle Tx,y\rangle=\langle x,Sy\rangle$ for all $x\in D(T)$ and $y\in D(S)$. The
relation is symmetric: taking complex conjugates gives
$\langle Sy,x\rangle=\langle y,Tx\rangle$, so $T$ is then a formal adjoint of $S$.
:::

:::{prf:definition} Adjoint of a densely defined operator
:label: def-unbounded-adjoint

Let $H$ and $K$ be Hilbert spaces over $\mathbb{F}$ and $T$ a densely defined
partially defined operator from $H$ to $K$. The *adjoint* $T^*$ of $T$ is the
partially defined operator from $K$ to $H$ with domain
$$
D(T^*)=\{y\in K:\text{there is }z\in H\text{ with }\langle Tx,y\rangle=\langle x,z\rangle
\text{ for all }x\in D(T)\}
$$
that sends $y\in D(T^*)$ to this vector $z$. The vector $z$ is unique: if $z'$ also
has this property, then $\langle x,z-z'\rangle=0$ for all $x$ in the dense subspace
$D(T)$, hence, as $x\mapsto\langle x,z-z'\rangle$ is continuous by the
Cauchy–Schwarz inequality, for $x=z-z'$, and $z=z'$. The domain $D(T^*)$ is a
subspace and $T^*$ is linear: $0\in D(T^*)$, with $z=0$, and for
$y,y'\in D(T^*)$, $\lambda\in\mathbb{F}$, and $x\in D(T)$,
$$
\langle Tx,y+\lambda y'\rangle=\langle x,T^*y\rangle+\bar\lambda\langle x,T^*y'\rangle
\quad\text{and}\quad\bar\lambda\langle x,T^*y'\rangle=\langle x,\lambda T^*y'\rangle,
$$
so $y+\lambda y'\in D(T^*)$ and $T^*(y+\lambda y')=T^*y+\lambda T^*y'$.
:::

:::{prf:proposition} The adjoint
:label: prop-unbounded-adjoint

Let $H$ and $K$ be Hilbert spaces over $\mathbb{F}$ and $T$ a densely defined
partially defined operator from $H$ to $K$.

1. A vector $y\in K$ lies in $D(T^*)$ if and only if the linear functional
   $x\mapsto\langle Tx,y\rangle$ on $D(T)$ is continuous for the norm of $H$.
1. $\langle Tx,y\rangle=\langle x,T^*y\rangle$ for all $x\in D(T)$ and
   $y\in D(T^*)$: $T^*$ is a formal adjoint of $T$, and $T$ is a formal adjoint of
   $T^*$.
1. Every formal adjoint $S$ of $T$ satisfies $S\subseteq T^*$: the adjoint is
   the largest formal adjoint of $T$.
:::

:::{prf:proof}
(1) If $y\in D(T^*)$, then $|\langle Tx,y\rangle|=|\langle x,T^*y\rangle|\leq
\|x\|\,\|T^*y\|$ for $x\in D(T)$ by the Cauchy–Schwarz inequality, so the
functional is bounded, hence continuous ({prf:ref}`prop-bounded-operators`).
Conversely, suppose that $\varphi(x)=\langle Tx,y\rangle$ is continuous on $D(T)$.
By {prf:ref}`prop-bounded-operators` there is $C$ with
$|\varphi(x)|\leq C\|x\|$ for $x\in D(T)$. Let $x\in H$ and choose $x_n\in D(T)$ with
$x_n\to x$, as $D(T)$ is dense. Since
$|\varphi(x_n)-\varphi(x_m)|\leq C\|x_n-x_m\|$, the sequence $(\varphi(x_n))$ is
Cauchy and converges; if also $x'_n\in D(T)$ and $x'_n\to x$, then
$|\varphi(x_n)-\varphi(x'_n)|\leq C\|x_n-x'_n\|\to0$. So $\psi(x)=\lim_n\varphi(x_n)$
depends only on $x$. The map $\psi$ is linear, $|\psi(x)|\leq C\|x\|$, and $\psi=\varphi$
on $D(T)$ (take $x_n=x$). By the Riesz–Fréchet theorem
({prf:ref}`thm-riesz-frechet`) there is $z\in H$ with $\psi(x)=\langle x,z\rangle$
for all $x\in H$; in particular $\langle Tx,y\rangle=\langle x,z\rangle$ for
$x\in D(T)$, and $y\in D(T^*)$.

(2) The identity is the definition of $T^*y$. So $T^*$ is a formal adjoint of $T$,
and $T$ is a formal adjoint of $T^*$ since the relation is symmetric
({prf:ref}`def-formal-adjoint`).

(3) Let $y\in D(S)$. Then $\langle Tx,y\rangle=\langle x,Sy\rangle$ for all
$x\in D(T)$, so $y\in D(T^*)$ and $T^*y=Sy$. Hence $S\subseteq T^*$.
:::

:::{prf:theorem} The graph of the adjoint
:label: thm-unbounded-adjoint-closed

Let $H$ and $K$ be Hilbert spaces over $\mathbb{F}$ and $T$ a densely defined
partially defined operator from $H$ to $K$. Let $K\oplus_2H$ be the inner product
space $K\times H$ with the inner product
$\langle(y,z),(y',z')\rangle=\langle y,y'\rangle+\langle z,z'\rangle$ (compare
{prf:ref}`prop-hilbert-dimension`), and let $V\colon H\times K\to K\times H$
be the linear map $V(x,y)=(y,-x)$. The graph of $T^*$ is the orthogonal complement
of $V(G(T))$ in $K\oplus_2H$:
$$
G(T^*)=V(G(T))^\perp=\{(y,z)\in K\times H:\langle Tx,y\rangle=\langle x,z\rangle
\text{ for all }x\in D(T)\}.
$$
In particular $G(T^*)$ is closed in $K\times H$, and $T^*$ is closed.
:::

:::{prf:proof}
The formula defines an inner product on $K\times H$, since each of its two terms is
linear in the first variable and conjugate symmetric, and
$\langle(y,z),(y,z)\rangle=\|y\|^2+\|z\|^2$ vanishes only for $(y,z)=0$. Its norm
$(\|y\|^2+\|z\|^2)^{1/2}$ lies between $\max\{\|y\|,\|z\|\}$ and
$\sqrt2\max\{\|y\|,\|z\|\}$, so it defines the product topology of $K\times H$.

For $(y,z)\in K\times H$ and $x\in D(T)$,
$\langle(y,z),V(x,Tx)\rangle=\langle(y,z),(Tx,-x)\rangle=\langle y,Tx\rangle-\langle
z,x\rangle$, which vanishes if and only if $\langle Tx,y\rangle=\langle x,z\rangle$
(take complex conjugates). So $(y,z)\in V(G(T))^\perp$ if and only if
$\langle Tx,y\rangle=\langle x,z\rangle$ for all $x\in D(T)$, which by
{prf:ref}`def-unbounded-adjoint` (and the uniqueness of $z$ shown there) holds
if and only if $y\in D(T^*)$ and $z=T^*y$, that is, $(y,z)\in G(T^*)$.

An orthogonal complement $W^\perp$ in an inner product space is closed: it is the
intersection, over $w\in W$, of the kernels of the functionals
$v\mapsto\langle v,w\rangle$, which are continuous by the Cauchy–Schwarz
inequality. So $G(T^*)$ is closed for the norm of $K\oplus_2H$, that is, in the
product topology, and $T^*$ is closed ({prf:ref}`def-closed-operator`).
:::

(sec-unbounded-self-adjoint)=
## Symmetric and self-adjoint operators

:::{prf:definition} Symmetric and self-adjoint operators
:label: def-unbounded-self-adjoint

Let $H$ be a Hilbert space over $\mathbb{F}$ and $T$ a densely defined partially
defined operator on $H$. The operator $T$ is *symmetric* if
$\langle Tx,y\rangle=\langle x,Ty\rangle$ for all $x,y\in D(T)$, that is, if $T$ is a
formal adjoint of itself, and *self-adjoint* if $T^*=T$, that is, if
$D(T^*)=D(T)$ and $T^*x=Tx$ for all $x\in D(T)$. Compare the Hellinger–Toeplitz
theorem ({prf:ref}`thm-hellinger-toeplitz`) for symmetric operators defined on the
whole of $H$.
:::

:::{prf:proposition} Symmetric operators
:label: prop-symmetric-operators

Let $H$ be a Hilbert space over $\mathbb{F}$ and $T$ a densely defined partially
defined operator on $H$.

1. $T$ is symmetric if and only if $T\subseteq T^*$.
1. If $T$ is symmetric, then $T$ is closable and $\overline{T}\subseteq T^*$.
1. If $T$ is self-adjoint, then $T$ is symmetric.
:::

:::{prf:proof}
(1) If $T$ is symmetric, it is a formal adjoint of itself, so $T\subseteq T^*$ by
{prf:ref}`prop-unbounded-adjoint`(3). Conversely, if $T\subseteq T^*$, then
for $x,y\in D(T)$, $\langle Tx,y\rangle=\langle x,T^*y\rangle=\langle x,Ty\rangle$ by
{prf:ref}`prop-unbounded-adjoint`(2).

(2) By (1), $T^*$ is an extension of $T$, and it is closed by
{prf:ref}`thm-unbounded-adjoint-closed`. So $T$ is closable by
{prf:ref}`prop-operator-closure`(5), and $\overline{T}\subseteq T^*$ by
{prf:ref}`prop-operator-closure`(3).

(3) If $T^*=T$, then $T\subseteq T^*$, and $T$ is symmetric by (1).
:::

:::{prf:proposition} Bounded operators
:label: prop-unbounded-adjoint-bounded

Let $H$ and $K$ be Hilbert spaces over $\mathbb{F}$ and $A\in B(H,K)$.

1. For every dense subspace $D$ of $H$, the adjoint of the densely defined
   partially defined operator $A|_D$ is the Hilbert space adjoint $A^*\in B(K,H)$ of $A$
   ({prf:ref}`def-hilbert-adjoint`), regarded as a partially defined operator
   with domain $K$: $(A|_D)^*=A^*$. In particular, for $D=H$, the adjoint of the
   everywhere defined operator $A$ is $A^*$.
1. Suppose that $K=H$, and regard $A$ as a partially defined operator with
   domain $H$. The following are equivalent: $A$ is self-adjoint; $A$ is symmetric;
   $A^*=A$ for the Hilbert space adjoint $A^*$ of $A$, that is, $A$ is self-adjoint
   in the sense of {prf:ref}`def-self-adjoint-operator`.
:::

:::{prf:proof}
(1) Let $y\in K$. The Hilbert space adjoint satisfies
$\langle Ax,y\rangle=\langle x,A^*y\rangle$ for all $x\in H$
({prf:ref}`def-hilbert-adjoint`), in particular for all $x\in D$. So
$y\in D((A|_D)^*)$ and $(A|_D)^*y=A^*y$. Hence $D((A|_D)^*)=K$ and $(A|_D)^*=A^*$.

(2) By (1), with $D=H$, the adjoint of $A$ as a partially defined operator is the
Hilbert space adjoint $A^*$, with domain $H$. So $A$ is self-adjoint if and only if
$A^*=A$. If $A^*=A$, then
$\langle Ax,y\rangle=\langle x,A^*y\rangle=\langle x,Ay\rangle$ for all $x,y\in H$,
and $A$ is symmetric. If $A$ is symmetric, then
$\langle x,A^*y\rangle=\langle Ax,y\rangle=\langle x,Ay\rangle$ for all $x,y\in H$;
taking $x=A^*y-Ay$ gives $A^*y=Ay$, so $A^*=A$.
:::

:::{prf:proposition} Self-adjoint operators are closed
:label: prop-self-adjoint-closed

Let $H$ be a Hilbert space over $\mathbb{F}$. Every self-adjoint partially defined
operator on $H$ is closed.
:::

:::{prf:proof}
If $T$ is self-adjoint, then $T=T^*$, which is closed by
{prf:ref}`thm-unbounded-adjoint-closed`.
:::

% history

A symmetric operator that is defined on the whole of a Hilbert space is bounded
({prf:ref}`thm-hellinger-toeplitz`). The paper of von Neumann of 1929 that extends the spectral
theory from bounded to unbounded operators therefore considers operators with a domain
{cite:p}`vonNeumann1929Operators`. It calls Hermitian the symmetric operators whose domain spans
a dense subspace, compares them by extension, and calls hypermaximal those that are called
self-adjoint here, a notion that it credits to E. Schmidt (Definitions 6, 7, and 9 of
{cite}`vonNeumann1929Operators`). The book of Stone of 1932 gives a systematic exposition
{cite:p}`Stone1932`. Schmüdgen counts the papers of Carleman, von Neumann, and Stone among the
pioneering works on unbounded symmetric and self-adjoint operators (Section 3.6 of
{cite}`Schmudgen2012`).

The method of graphs, on which this page rests, is due to von Neumann, in a paper of 1932 on
adjoint operators {cite:p}`vonNeumann1932Adjungierte`; see the notes of Rudin (Appendix B of
{cite}`Rudin1991`), Reed and Simon (Notes to Section VIII.1, p. 305 of {cite}`ReedSimon1980`),
and Schmüdgen (Section 3.6 of {cite}`Schmudgen2012`). In particular the adjoint is found from the orthogonal complement of a graph, as in
{prf:ref}`thm-unbounded-adjoint-closed`.

The text follows the books of Weidmann (Chapters 4 and 5 of {cite}`Weidmann1980`) and Schmüdgen
(Chapters 1 and 3 of {cite}`Schmudgen2012`). Both treat operators between Hilbert spaces; the
results on closed operators, closures, and cores are stated here for normed spaces. In the
terminology of Weidmann an operator is Hermitian if it satisfies the identity of
{prf:ref}`def-unbounded-self-adjoint`, and symmetric if it is also densely defined (Section 4.4
of {cite}`Weidmann1980`); Schmüdgen calls it symmetric in both cases (Definition 3.1 of
{cite}`Schmudgen2012`). Closures, adjoints, and symmetric and self-adjoint operators are treated
also in the book of Reed and Simon, for operators on one Hilbert space (Sections VIII.1 and VIII.2
of {cite}`ReedSimon1980`). They call an operator closable if it has a closed extension, which is
equivalent to {prf:ref}`def-closed-operator` by {prf:ref}`prop-operator-closure`, and symmetric
operators are for them densely defined.

% formalisation-note

The statements on this page are formalised in Mathlib, in the files
`Mathlib/LinearAlgebra/LinearPMap.lean` (by Yury Kudryashov and Moritz
Doll), `Mathlib/Topology/Algebra/Module/LinearPMap.lean` and
`Mathlib/Analysis/InnerProductSpace/LinearPMap.lean` (by Moritz Doll), with
the self-adjoint bounded operators in
`Mathlib/Analysis/InnerProductSpace/Adjoint.lean` (by Frédéric Dupuis and
Heather Macbeth). There
a partially defined operator is a partially defined linear map
(`LinearPMap`), extension is the order $\le$, and the closure and the adjoint
are defined for every partially defined operator, with conventional values for the
operators that are not closable or not densely defined; the notes of the links say
how these definitions compare with the ones here.
