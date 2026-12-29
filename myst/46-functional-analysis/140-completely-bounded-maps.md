(sec-completely-bounded-maps)=
# Completely bounded maps

A linear map $u\colon A\to B$ between C*-algebras is completely bounded if the maps $M_n(A)\to M_n(B)$ that apply $u$ to every entry of a
matrix have norms that are bounded independently of $n$. These norms can grow with $n$: for the transposition of the $k\times k$ matrices
they grow from $1$ to $k$. Every $*$-homomorphism, every completely positive map, and every bounded map into a commutative C*-algebra is
completely bounded, and its norm does not change on matrices. For a map into $M_n$ it is enough to know the norm on the matrices of size
$n$.

This page contains the following statements.

* {prf:ref}`def-completely-bounded`: completely bounded maps and their norm.
* {prf:ref}`prop-cb-norm`: the Banach space of the completely bounded maps.
* {prf:ref}`prop-homomorphisms-completely-contractive`: $*$-homomorphisms.
* {prf:ref}`thm-completely-positive-cb-norm`: completely positive maps.
* {prf:ref}`thm-cb-commutative-range`: maps into a commutative C*-algebra, and functionals.
* {prf:ref}`ex-maps-from-scalars`: maps of the complex numbers.
* {prf:ref}`ex-transpose-cb-norm`: the transposition.
* {prf:ref}`lem-vectors-few-coordinates`: families of $n$ vectors and isometries.
* {prf:ref}`thm-smith-completely-bounded`: maps into the matrices of size $n$.

Throughout, $A$, $B$, and $C$ are C*-algebras ({prf:ref}`def-cstar-algebra`). The norm of $M_n(A)$ is the C*-norm of
{prf:ref}`thm-matrices-cstar-algebra`. If $A\subseteq B(K)$ for a Hilbert space $K$, it is the norm of the operators on $K^n$
({prf:ref}`prop-matrix-homomorphisms`). By {prf:ref}`thm-gelfand-naimark` we can always choose such a space $K$. For a linear map
$u\colon A\to B$ we write $u_n\colon M_n(A)\to M_n(B)$ for the map $[a_{ij}]\mapsto[u(a_{ij})]$, and $e_{ij}$ denotes the matrix with the entry $1$ at the place $(i,j)$ and $0$ elsewhere. Inner
products of Hilbert spaces are linear in the first variable.

:::{prf:definition} Completely bounded map
:label: def-completely-bounded

Let $u\colon A\to B$ be a bounded linear map. By {prf:ref}`thm-matrices-cstar-algebra`,
$\|u_n(a)\|\leq\sum_{i,j}\|u(a_{ij})\|\leq n^2\|u\|\,\|a\|$ for $a\in M_n(A)$, so every $u_n$ is bounded. The map $u$ is *completely
bounded* if

$$
\|u\|_{\mathrm{cb}}=\sup_{n\geq1}\|u_n\|<\infty,
$$

and $\|u\|_{\mathrm{cb}}$ is its *completely bounded norm*. We write $CB(A,B)$ for the set of the completely bounded maps $A\to B$. The
map $u$ is a *complete contraction* if $\|u\|_{\mathrm{cb}}\leq1$, and a *complete isometry* if all maps $u_n$ are isometric. It
is a *complete quotient map* if every $u_n$ maps the open unit ball of $M_n(A)$ onto the open unit ball of $M_n(B)$.
:::

:::{prf:proposition} The space of the completely bounded maps
:label: prop-cb-norm

1. For every bounded linear map $u\colon A\to B$ we have $\|u\|=\|u_1\|\leq\|u_2\|\leq\|u_3\|\leq\dotsb$.
1. $CB(A,B)$ is a linear space, $\|\cdot\|_{\mathrm{cb}}$ is a norm on it, and it is complete for this norm.
1. If $u\in CB(A,B)$ and $v\in CB(B,C)$, then $vu\in CB(A,C)$ and $\|vu\|_{\mathrm{cb}}\leq\|v\|_{\mathrm{cb}}\|u\|_{\mathrm{cb}}$.

:::

:::{prf:proof}
(1) To add a row and a column of zeros is an injective $*$-homomorphism $M_n(A)\to M_{n+1}(A)$, hence isometric
({prf:ref}`thm-homomorphisms`), and it commutes with the maps $u_n$ and $u_{n+1}$.

(2) We have $(u+\lambda v)_n=u_n+\lambda v_n$, and $\|u\|\leq\|u\|_{\mathrm{cb}}$ by (1). So $CB(A,B)$ is a linear space with the norm
$\|\cdot\|_{\mathrm{cb}}$. Let $(u^{(k)})_k$ be a Cauchy sequence for this norm. It is a Cauchy sequence for the operator norm, so it
converges in this norm to a bounded linear map $u$. Let $\varepsilon>0$, and let $k_0$ be such that
$\|u^{(l)}-u^{(k)}\|_{\mathrm{cb}}\leq\varepsilon$ for $k,l\geq k_0$. For $a\in M_n(A)$ the matrices $u^{(l)}_n(a)$ converge to $u_n(a)$,
because the entries converge. So $\|u_n(a)-u^{(k)}_n(a)\|\leq\varepsilon\|a\|$ for $k\geq k_0$ and all $n$. Hence
$\|u-u^{(k)}\|_{\mathrm{cb}}\leq\varepsilon$ for $k\geq k_0$. So $u$ is completely bounded and is the limit of the sequence.

(3) This follows from $(vu)_n=v_nu_n$.
:::

:::{prf:proposition} Homomorphisms
:label: prop-homomorphisms-completely-contractive

Let $\pi\colon A\to B$ be a $*$-homomorphism. Then $\pi$ is a complete contraction. If $\pi$ is injective, it is a complete isometry. If
$\pi$ is surjective, it is a complete quotient map.
:::

:::{prf:proof}
By {prf:ref}`prop-matrix-homomorphisms` every $\pi_n$ is a $*$-homomorphism, and it is injective if $\pi$ is. So the first two claims
follow from {prf:ref}`thm-homomorphisms`. Let $\pi$ be surjective. Then $\pi_n$ is surjective. By {prf:ref}`thm-quotients-cs` and
{prf:ref}`thm-homomorphisms` it induces an isometric isomorphism of the quotient $M_n(A)/\ker\pi_n$ onto $M_n(B)$. The norm of the
quotient is the infimum of the norms in a coset. So every $b\in M_n(B)$ with $\|b\|<1$ is $\pi_n(a)$ for some $a$ with $\|a\|<1$.
:::

:::{prf:theorem} Completely positive maps
:label: thm-completely-positive-cb-norm

Let $u\colon A\to B$ be completely positive. Then $\|u_n\|=\|u\|$ for all $n$. So $u$ is completely bounded and
$\|u\|_{\mathrm{cb}}=\|u\|$. If $A$ has a unit, then $\|u\|_{\mathrm{cb}}=\|u(1)\|$.
:::

:::{prf:proof}
Let $B\subseteq B(H)$, and let $(K,\pi,V)$ be a minimal dilation of $u$ ({prf:ref}`thm-uniqueness-minimal-dilation`). Let
$V_n\colon H^n\to K^n$ be the operator that applies $V$ to every coordinate. Then $u_n(a)=V_n^*\pi_n(a)V_n$ for $a\in M_n(A)$, and
$\|V_n\|^2=\|V\|^2=\|u\|$. So $\|u_n(a)\|\leq\|u\|\,\|a\|$. The other inequality is in {prf:ref}`prop-cb-norm`, and the last claim is
{prf:ref}`thm-positive-map-norm`.
:::

:::{prf:theorem} Maps into a commutative C*-algebra
:label: thm-cb-commutative-range

Let $B$ be commutative, and let $u\colon A\to B$ be a bounded linear map. Then $\|u_n\|=\|u\|$ for all $n$, and so
$\|u\|_{\mathrm{cb}}=\|u\|$. In particular, $\|f\|_{\mathrm{cb}}=\|f\|$ for every bounded linear functional $f$ on $A$.
:::

:::{prf:proof}
By {prf:ref}`prop-cb-norm` it is enough to show $\|u_n\|\leq\|u\|$. First let $B=\mathbb{C}$. Let $A\subseteq B(K)$, let
$a\in M_n(A)$, let $x,y\in\mathbb{C}^n$ be unit vectors, and let $c=\sum_{i,j}\overline{y_i}a_{ij}x_j\in A$. For $h,k\in K$ we have

$$
|\langle ch,k\rangle|=|\langle a(x_1h,\dots,x_nh),(y_1k,\dots,y_nk)\rangle|\leq\|a\|\,\|h\|\,\|k\|.
$$

So $\|c\|\leq\|a\|$, and $|\langle u_n(a)x,y\rangle|=|u(c)|\leq\|u\|\,\|a\|$. Hence $\|u_n(a)\|\leq\|u\|\,\|a\|$.

In the general case let $B=C_0(X)$ with a locally compact Hausdorff space $X$ ({prf:ref}`thm-commutative-gelfand-naimark`). For $t\in X$
let $f_t(a)=u(a)(t)$. This is a functional on $A$ with $\|f_t\|\leq\|u\|$. The map $b\mapsto([b_{ij}(t)])_{t\in X}$ is an injective
$*$-homomorphism of $M_n(C_0(X))$ into the product of the C*-algebras $M_n$ over $t\in X$ ({prf:ref}`prop-product-cstar-algebras`).
It is isometric by {prf:ref}`thm-homomorphisms`. So for $a\in M_n(A)$ the first case gives

$$
\|u_n(a)\|=\sup_{t\in X}\|(f_t)_n(a)\|\leq\|u\|\,\|a\|.
$$
:::

:::{prf:example} Maps of the complex numbers
:label: ex-maps-from-scalars

For $b\in B$ let $u^b\colon\mathbb{C}\to B$ be the map $\lambda\mapsto\lambda b$. Then $b\mapsto u^b$ is an isometric isomorphism of $B$ onto
$CB(\mathbb{C},B)$. Every linear map $\mathbb{C}\to B$ has this form, and $\|u^b\|=\|b\|$. If $B\subseteq B(K)$ and
$\lambda=[\lambda_{ij}]\in M_n$, then the operator $[\lambda_{ij}b]$ on $K^n$ is the product of $[\lambda_{ij}1]$, which has the norm
$\|\lambda\|$, and the diagonal operator with the entries $b$. So $\|u^b_n\|\leq\|b\|$ for all $n$.
:::

:::{prf:example} Transposition
:label: ex-transpose-cb-norm

Let $n\geq1$, and let $\tau\colon M_n\to M_n$ be the transposition $x\mapsto x^{\mathrm{t}}$. Then $\|\tau\|=1$, but

$$
\|\tau\|_{\mathrm{cb}}=\|\tau_n\|=n.
$$

The transpose of $x$ is the matrix of the complex conjugates of the entries of $x^*$, so $\|\tau\|=1$.

Consider the elements $e=[e_{ij}]$ and $w=[e_{ji}]=\tau_n(e)$ of $M_n(M_n)$. We have $e^*=e$ and $e^2=ne$, so $\|e\|=n$. Also $w^*=w$, and the
entry of $w^2$ at the place $(i,j)$ is $\sum_ke_{ki}e_{jk}$. This is $0$ for $i\neq j$ and $\sum_ke_{kk}=1$ for $i=j$. So $w^2=1$ and
$\|w\|=1$. Since $\tau_n(w)=e$, we get $\|\tau_n\|\geq n$.

For the upper bound we use $x^{\mathrm{t}}=\sum_{i,j}e_{ij}xe_{ij}$ for $x\in M_n$. Let $E_{ij}\in M_k(M_n)$ be the diagonal matrix with
$k$ entries $e_{ij}$. Then $\tau_k(a)=\sum_{i,j}E_{ij}aE_{ij}$ for $a\in M_k(M_n)$. This is the product of the row with the
$n^2$ entries $E_{ij}$, the diagonal matrix with $n^2$ entries $a$, and the column with the entries $E_{ij}$. The square of the norm of the row is
$\|\sum_{i,j}E_{ij}E_{ij}^*\|=n$, because $\sum_{i,j}e_{ij}e_{ij}^*=\sum_{i,j}e_{ii}=n1$. The square of the norm of the column is
$\|\sum_{i,j}E_{ij}^*E_{ij}\|=n$. So $\|\tau_k(a)\|\leq n\|a\|$ for all $k$.
:::

This leads to bounded maps that are not completely bounded. On the C*-algebra $K(\ell^2)$ of the compact operators, the transposition of the
matrices with respect to the standard basis is isometric, and it induces the map of {prf:ref}`ex-transpose-cb-norm` on the corner $M_n$ for
every $n$. Hence it is not completely bounded.

For maps into $M_n$ this cannot happen. The reason is that $n$ vectors in $\mathbb{C}^k$ lie in a subspace of dimension at most $n$.

:::{prf:lemma} Few vectors
:label: lem-vectors-few-coordinates

Let $k\geq n\geq1$, and let $\xi_1,\dots,\xi_n\in\mathbb{C}^k$. Then there are a complex $k\times n$ matrix $w$ with $w^*w=1$ and vectors
$\eta_1,\dots,\eta_n\in\mathbb{C}^n$ with $\xi_j=w\eta_j$ and $\|\eta_j\|=\|\xi_j\|$ for all $j$.
:::

:::{prf:proof}
There is a subspace $L$ of $\mathbb{C}^k$ of dimension $n$ that contains $\xi_1,\dots,\xi_n$. Let the columns of $w$ be an orthonormal basis
of $L$, and let $\eta_j=w^*\xi_j$. Then $w^*w=1$, and $ww^*$ is the orthogonal projection onto $L$. So $w\eta_j=\xi_j$ and
$\|\eta_j\|=\|w\eta_j\|=\|\xi_j\|$.
:::

:::{prf:theorem} Smith's lemma
:label: thm-smith-completely-bounded

Let $n\geq1$, and let $u\colon A\to M_n$ be a bounded linear map. Then $u$ is completely bounded, $\|u_k\|\leq\|u_n\|$ for all $k\geq1$, and
$\|u\|_{\mathrm{cb}}=\|u_n\|$.
:::

:::{prf:proof}
By {prf:ref}`prop-cb-norm` it is enough to show $\|u_k\|\leq\|u_n\|$ for $k>n$. Let $a=[a_{pq}]\in M_k(A)$. The matrix
$u_k(a)\in M_k(M_n)$ acts on $(\mathbb{C}^n)^k$. Let $\xi=(\xi_{qj})$ and $\zeta=(\zeta_{pi})$ be unit vectors in this space, where
$p,q\leq k$ and $i,j\leq n$. Then

$$
\langle u_k(a)\xi,\zeta\rangle=\sum_{p,q\leq k}\,\sum_{i,j\leq n}u(a_{pq})_{ij}\,\xi_{qj}\overline{\zeta_{pi}}.
$$

We apply {prf:ref}`lem-vectors-few-coordinates` to the vectors $\xi_{\cdot j}=(\xi_{qj})_q\in\mathbb{C}^k$ for $j\leq n$, and to the
vectors $\zeta_{\cdot i}=(\zeta_{pi})_p$ for $i\leq n$. We get $k\times n$ matrices $w$ and $v$ with $w^*w=1$ and $v^*v=1$, and numbers
$\eta_{sj}$ and $\theta_{ri}$ for $r,s\leq n$ with

$$
\xi_{qj}=\sum_{s\leq n}w_{qs}\eta_{sj},\qquad\zeta_{pi}=\sum_{r\leq n}v_{pr}\theta_{ri},\qquad
\sum_{s,j}|\eta_{sj}|^2=\sum_{r,i}|\theta_{ri}|^2=1.
$$

Let $a'\in M_n(A)$ be the matrix with the entries $a'_{rs}=\sum_{p,q}\overline{v_{pr}}\,a_{pq}\,w_{qs}$. If we put the two sums into the
formula above, we get

$$
\langle u_k(a)\xi,\zeta\rangle=\sum_{r,s\leq n}\,\sum_{i,j\leq n}u(a'_{rs})_{ij}\,\eta_{sj}\overline{\theta_{ri}}
=\langle u_n(a')\eta,\theta\rangle.
$$

Let $A\subseteq B(K)$. The matrices $w$ and $v$ define isometries $K^n\to K^k$, and $a'$ is the operator $v^*aw$ on $K^n$. So
$\|a'\|\leq\|a\|$, and $|\langle u_k(a)\xi,\zeta\rangle|\leq\|u_n\|\,\|a\|$. This proves $\|u_k(a)\|\leq\|u_n\|\,\|a\|$.
:::

{prf:ref}`ex-transpose-cb-norm` shows that no size $k<n$ is enough for all maps into $M_n$. Indeed, the transposition of $M_k(M_n)=M_{kn}$
is isometric, and it is the composition of $\tau_k$ with the transposition of the $k\times k$ matrices of blocks, whose norm is at most $k$
by the same example with $k$ in place of $n$. So $\|\tau_k\|\leq k<n=\|\tau_n\|$.

% history

Arveson defined completely contractive and completely isometric maps in 1969, together with
completely positive maps on subspaces of C*-algebras (Definition 1.2.1 of {cite}`Arveson1969`).
The theory of the completely bounded maps came later. Pisier reports that their factorisation was
found in the early 1980s in independent works of Wittstock, Haagerup, and Paulsen (Section 1.8 of
{cite}`Pisier2020`). The factorisation and the extension theorem that belongs to it are proved
on [](#sec-factorisation-of-completely-bounded-maps), in {prf:ref}`thm-cb-factorisation` and
{prf:ref}`thm-cb-extension`.

Smith proved {prf:ref}`thm-smith-completely-bounded` for C*-algebras with unit (Theorem 2.10 of
{cite}`Smith1983`), and Paulsen credits it to him (Chapter 8, Notes of {cite}`Paulsen2002`). Smith
reports that Loebl had conjectured it (p. 163 of {cite}`Smith1983`). The proof given here is in
substance that of Smith: vectors are moved into $n$ coordinates, and one takes the corresponding
corner of the matrix. Paulsen proves the theorem for maps on operator spaces, with a positive
functional on the matrices over an operator system (Proposition 8.11 of {cite}`Paulsen2002`). The
transposition on an infinite-dimensional Hilbert space is Paulsen's first example of a bounded map
that is not completely bounded (Chapter 1, pp. 5–6 of {cite}`Paulsen2002`). Paulsen and Pisier
define the completely bounded maps on operator spaces, that is, on linear subspaces of C*-algebras
with the norms of the matrices over them. This page treats only maps that are defined on
C*-algebras.

% formalisation-note

Mathlib has the C*-algebra of the matrices, in the file `CStarMatrix.lean` of the folder `Mathlib/Analysis/CStarAlgebra` by
Frédéric Dupuis. Completely bounded maps were not found in Mathlib at this commit. The results of this page are in the library Tau Ceti, in
files by the Tau Ceti contributors in the folder `TauCeti/Analysis/CStarAlgebra`: the norm and the transposition in
`CompletelyBounded/Basic.lean`, commutative ranges in `CompletelyBounded/Commutative.lean`, the space of the completely bounded
maps in `CompletelyBounded/Maps.lean`, isometries and quotients in `Isometry.lean` and `Quotient.lean` of the same
folder, Smith's lemma in `CompletelyBounded/Smith.lean`, and completely positive maps in
`CompletelyPositiveMap/CompletelyBounded.lean`.
