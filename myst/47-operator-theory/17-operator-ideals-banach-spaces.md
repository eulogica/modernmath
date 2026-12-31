(sec-operator-ideals-banach-spaces)=
# Operator ideals on Banach spaces

An operator ideal is a class of operators between Banach spaces that is stable under sums and under products with arbitrary operators. The nuclear operators and the absolutely summing operators are two such classes, each with a norm of its
own. For example, an operator between Hilbert spaces is nuclear if and only if it is of trace class, and every operator from $\ell^1$ to $\ell^2$ is absolutely summing. Other ideals are defined by means of numbers
that measure how well an operator is approximated by operators of finite rank.

This page contains the following statements.

- {prf:ref}`def-nuclear-operator`, {prf:ref}`prop-nuclear-operators`, and {prf:ref}`thm-nuclear-trace-class`: nuclear operators and their
  relation to the trace class.
- {prf:ref}`def-absolutely-summing-operator` and {prf:ref}`prop-absolutely-summing-operators`: absolutely $p$-summing operators.
- {prf:ref}`thm-pietsch-domination`: Pietsch's domination and factorisation theorem.
- {prf:ref}`cor-dvoretzky-rogers`: the Dvoretzky–Rogers theorem, which says that the identity operator of an infinite-dimensional Banach
  space is not absolutely summing.
- {prf:ref}`thm-grothendieck-inequality` and {prf:ref}`thm-grothendieck-summing`: Grothendieck's inequality and operators from $L^1$ to a
  Hilbert space.
- {prf:ref}`def-s-numbers` and {prf:ref}`thm-s-numbers`: $s$-number sequences.
- {prf:ref}`def-gelfand-kolmogorov-numbers` and {prf:ref}`prop-gelfand-kolmogorov-numbers`: Gelfand numbers and Kolmogorov numbers.

Throughout, the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, and $W$, $X$, $Y$, and $Z$ are Banach spaces over $\mathbb{F}$. The closed unit ball of $X$ is $B_X$, and $X^*$ is the dual space. For $f\in X^*$ and
$y\in Y$ let $f\otimes y$ be the operator $x\mapsto f(x)y$ from $X$ to $Y$. Its norm is $\|f\|\|y\|$. The numbers $a_n(T)$ with $n\geq1$ are the approximation numbers ({prf:ref}`def-approximation-numbers`).

:::{prf:definition} Nuclear operators
:label: def-nuclear-operator

An operator $T\in B(X,Y)$ is *nuclear* if there are sequences $(f_n)_{n\geq1}$ in $X^*$ and $(y_n)_{n\geq1}$ in $Y$ with

$$
\sum_{n=1}^\infty\|f_n\|\,\|y_n\|<\infty\qquad\text{and}\qquad Tx=\sum_{n=1}^\infty f_n(x)\,y_n\text{ for all }x\in X.
$$

The *nuclear norm* $\nu(T)$ is the infimum of the numbers $\sum_n\|f_n\|\|y_n\|$ over all such sequences. The set of nuclear operators from
$X$ to $Y$ is written $\mathcal{N}(X,Y)$.
:::

For $0<r<1$ the stronger condition $\sum_n(\|f_n\|\,\|y_n\|)^r<\infty$ defines the $r$-nuclear operators of {prf:ref}`def-toi-nuclear`.

:::{prf:proposition} Properties of nuclear operators
:label: prop-nuclear-operators

1. $\mathcal{N}(X,Y)$ is a linear subspace of $B(X,Y)$, and it is a Banach space with the norm $\nu$. Moreover $\|T\|\leq\nu(T)$ for $T\in\mathcal{N}(X,Y)$.
1. If $T\in\mathcal{N}(X,Y)$, $R\in B(Y,Z)$, and $Q\in B(W,X)$, then $RTQ\in\mathcal{N}(W,Z)$ and $\nu(RTQ)\leq\|R\|\,\nu(T)\,\|Q\|$.
1. $\nu(f\otimes y)=\|f\|\|y\|$ for $f\in X^*$ and $y\in Y$. Every operator of finite rank is nuclear, and these operators are dense in $\mathcal{N}(X,Y)$ for the norm $\nu$. Every nuclear operator is compact.
1. There is a unique operator $J\colon X^*\mathbin{\widehat\otimes_\pi}Y\to B(X,Y)$ that sends every elementary tensor $f\otimes y$ to the operator $f\otimes y$. Its image is
   $\mathcal{N}(X,Y)$, and it induces an isometric isomorphism of $(X^*\mathbin{\widehat\otimes_\pi}Y)/\ker J$ onto $\mathcal{N}(X,Y)$ with the norm $\nu$.
:::

:::{prf:proof}
(1) and (4) The bilinear map $(f,y)\mapsto f\otimes y$ from $X^*\times Y$ to $B(X,Y)$ has norm at most $1$. By
{prf:ref}`cor-projective-tensor-product-universal`(1) it corresponds to a unique operator $J$, and $\|J\|\leq1$. By
{prf:ref}`thm-projective-tensor-series` every $u\in X^*\mathbin{\widehat\otimes_\pi}Y$ is the sum of a series $\sum_nf_n\otimes y_n$ with
$\sum_n\|f_n\|\|y_n\|<\infty$, and $\pi(u)$ is the infimum of these sums. Then $(Ju)x=\sum_nf_n(x)y_n$ for $x\in X$. Conversely, sequences
as in {prf:ref}`def-nuclear-operator` define an element $u=\sum_nf_n\otimes y_n$ with $Ju=T$. So the image of $J$ is $\mathcal{N}(X,Y)$, and

$$
\nu(T)=\inf\{\pi(u):u\in X^*\mathbin{\widehat\otimes_\pi}Y,\ Ju=T\}\qquad\text{for }T\in\mathcal{N}(X,Y).
$$

This is the norm of the quotient space $(X^*\mathbin{\widehat\otimes_\pi}Y)/\ker J$, which is a Banach space by
{prf:ref}`prop-quotient-space`. This proves (4) and the first claim of (1). Since $\|J\|\leq1$, we have $\|T\|\leq\nu(T)$.

(2) If $Tx=\sum_nf_n(x)y_n$, then $RTQw=\sum_nf_n(Qw)Ry_n$, and $\|f_n\circ Q\|\|Ry_n\|\leq\|Q\|\|R\|\|f_n\|\|y_n\|$.

(3) Clearly $\nu(f\otimes y)\leq\|f\|\|y\|$, and $\|f\|\|y\|=\|f\otimes y\|\leq\nu(f\otimes y)$ by (1). Let $T$ have finite rank, and let $y_1,\dots,y_m$ be a basis of its image. The coordinate functionals of this basis are continuous
({prf:ref}`thm-finite-dimensional-norms`). So $T=\sum_{i\leq m}f_i\otimes y_i$ with $f_i\in X^*$, and $T$ is nuclear. If $T$ is nuclear with sequences as in the definition, then $\nu(T-\sum_{n\leq m}f_n\otimes y_n)\leq\sum_{n>m}\|f_n\|\|y_n\|\to0$ for $m\to\infty$. So
the operators of finite rank are dense, and $T$ is a limit of them also in the operator norm. Hence $T$ is compact by {prf:ref}`prop-compact-operators`.
:::

:::{prf:theorem} Nuclear operators and the trace class
:label: thm-nuclear-trace-class

Let $H$ and $K$ be Hilbert spaces and $T\in B(H,K)$. Then $T$ is nuclear if and only if $T$ is of trace class, and in this case $\nu(T)=\|T\|_1$.
:::

:::{prf:proof}
By the Riesz–Fréchet theorem ({prf:ref}`thm-riesz-frechet`) every $f\in H^*$ is $f(z)=\langle z,y\rangle$ for a unique $y\in H$, and $\|f\|=\|y\|$. Then $f\otimes x$ is the operator $\theta_{x,y}$ for $x\in K$. So the claim is
{prf:ref}`thm-trace-class-series`.
:::

:::{prf:definition} Absolutely summing operators
:label: def-absolutely-summing-operator

Let $1\leq p<\infty$. For $x_1,\dots,x_n\in X$ let

$$
w_p(x_1,\dots,x_n)=\sup_{f\in B_{X^*}}\Bigl(\sum_{i=1}^n|f(x_i)|^p\Bigr)^{1/p}.
$$

An operator $T\in B(X,Y)$ is *absolutely $p$-summing* if there is a constant $C\geq0$ with

$$
\Bigl(\sum_{i=1}^n\|Tx_i\|^p\Bigr)^{1/p}\leq C\,w_p(x_1,\dots,x_n)\qquad\text{for all }n\geq1\text{ and }x_1,\dots,x_n\in X.
$$

The least such constant is $\pi_p(T)$, and $\pi_p(T)=\infty$ if there is none. The set of absolutely $p$-summing operators from $X$ to $Y$
is written $\Pi_p(X,Y)$. Absolutely $1$-summing operators are also called *absolutely summing*.
:::

:::{prf:proposition} Properties of absolutely summing operators
:label: prop-absolutely-summing-operators

Let $1\leq p<\infty$ and $T\in B(X,Y)$.

1. $\Pi_p(X,Y)$ is a linear subspace of $B(X,Y)$, and it is a Banach space with the norm $\pi_p$. Moreover $\|T\|\leq\pi_p(T)$.
1. If $T\in\Pi_p(X,Y)$, $R\in B(Y,Z)$, and $Q\in B(W,X)$, then $RTQ\in\Pi_p(W,Z)$ and $\pi_p(RTQ)\leq\|R\|\,\pi_p(T)\,\|Q\|$.
1. $\pi_p(f\otimes y)=\|f\|\|y\|$ for $f\in X^*$ and $y\in Y$. So every operator of finite rank is absolutely $p$-summing.
1. If $p\leq q<\infty$, then $\pi_q(T)\leq\pi_p(T)$, and so $\Pi_p(X,Y)\subseteq\Pi_q(X,Y)$.
1. $T$ is absolutely summing if and only if $\sum_n\|Tx_n\|<\infty$ for every unconditionally convergent series $\sum_nx_n$ in $X$.
:::

:::{prf:proof}
(1) By the Hahn–Banach theorem ({prf:ref}`thm-hahn-banach`), $w_p(x)=\|x\|$ for a single vector $x\in X$. So $\|T\|\leq\pi_p(T)$. The triangle inequality in $\ell^p$ shows that $\Pi_p(X,Y)$ is a linear space with the norm $\pi_p$. Let $(T_m)$ be a Cauchy
sequence for $\pi_p$. It has a limit $T$ in $B(X,Y)$. If $\pi_p(T_l-T_m)\leq\varepsilon$ for $l,m\geq m_0$, then
$(\sum_i\|(T_l-T_m)x_i\|^p)^{1/p}\leq\varepsilon\,w_p(x_1,\dots,x_n)$, and for $l\to\infty$ we get $\pi_p(T-T_m)\leq\varepsilon$ for $m\geq m_0$. So $T\in\Pi_p(X,Y)$, and $T_m\to T$ for $\pi_p$.

(2) For $w_1,\dots,w_n\in W$ and $f\in B_{X^*}$ the functional $f\circ Q$ has norm at most $\|Q\|$. So $w_p(Qw_1,\dots,Qw_n)\leq\|Q\|\,w_p(w_1,\dots,w_n)$, and the claim follows.

(3) We have $(\sum_i\|f(x_i)y\|^p)^{1/p}\leq\|y\|\|f\|w_p(x_1,\dots,x_n)$, and $\|f\|\|y\|=\|f\otimes y\|\leq\pi_p(f\otimes y)$ by (1). Every operator of finite rank is a finite sum of operators $f\otimes y$, since the coordinates with respect to a basis of its
image are continuous ({prf:ref}`thm-finite-dimensional-norms`).

(4) Let $p<q$ and $\pi_p(T)<\infty$. Let $x_1,\dots,x_n\in X$, $S=\sum_i\|Tx_i\|^q$, and $\lambda_i=\|Tx_i\|^{q/p-1}$. Then
$\|T(\lambda_ix_i)\|^p=\|Tx_i\|^q$. For $f\in B_{X^*}$, Hölder's inequality ({prf:ref}`thm-hoelder-inequality-integrals`) for the exponents
$q/(q-p)$ and $q/p$ gives

$$
\sum_i\lambda_i^p|f(x_i)|^p\leq\Bigl(\sum_i\lambda_i^{pq/(q-p)}\Bigr)^{1-p/q}\Bigl(\sum_i|f(x_i)|^q\Bigr)^{p/q}\leq S^{1-p/q}\,w_q(x_1,\dots,x_n)^p,
$$

since $\lambda_i^{pq/(q-p)}=\|Tx_i\|^q$. So $S\leq\pi_p(T)^pS^{1-p/q}w_q(x_1,\dots,x_n)^p$, and hence
$S^{1/q}\leq\pi_p(T)\,w_q(x_1,\dots,x_n)$.

(5) Let $T$ be absolutely summing, and let $\sum_nx_n$ converge unconditionally. Then $\sum_n|f(x_n)|<\infty$ for every $f\in X^*$ ({prf:ref}`def-unconditional-convergence`). The operators $f\mapsto(f(x_1),\dots,f(x_n))$ from $X^*$ to $\ell^1$ are therefore
pointwise bounded, and by {prf:ref}`thm-uniform-boundedness` the numbers $w_1(x_1,\dots,x_n)$ are bounded by a constant $M$. So $\sum_n\|Tx_n\|\leq\pi_1(T)M$.

Conversely let $T$ not be absolutely summing. For every $k\geq1$ there is a finite family in $X$ for which the sum of the norms of the images under $T$ is larger than $2^k$ times its value of $w_1$. After multiplication by a constant this sum is $1$, and the value of
$w_1$ is less than $2^{-k}$. Write these families one after the other as a sequence $(x_n)$. If $F$ is a finite set of indices that belong to the families with numbers $j\geq k$, then
$\|\sum_{n\in F}x_n\|=\sup_{f\in B_{X^*}}|\sum_{n\in F}f(x_n)|\leq\sum_{j\geq k}2^{-j}=2^{1-k}$. By Cauchy's criterion every rearrangement of $\sum_nx_n$ converges. But $\sum_n\|Tx_n\|=\infty$.
:::

:::{prf:theorem} Pietsch's domination and factorisation theorem
:label: thm-pietsch-domination

Let $1\leq p<\infty$, $T\in B(X,Y)$, and $C\geq0$, and let $B_{X^*}$ carry the weak* topology. The following are equivalent.

1. $T$ is absolutely $p$-summing with $\pi_p(T)\leq C$.
1. There is a regular Borel probability measure $\mu$ on $B_{X^*}$ with

   $$
   \|Tx\|\leq C\Bigl(\int_{B_{X^*}}|f(x)|^p\,d\mu(f)\Bigr)^{1/p}\qquad\text{for all }x\in X.
   $$
1. There are a regular Borel probability measure $\mu$ on $B_{X^*}$ and an operator $S$ with $\|S\|\leq C$ from the closure of $J(X)$ in
   $L^p(\mu)$ to $Y$ such that $T=SJ$. Here $J\colon X\to L^p(\mu)$ is the operator with $(Jx)(f)=f(x)$.
:::

:::{prf:proof}
(2)$\Rightarrow$(1) For $x_1,\dots,x_n\in X$ we have $\sum_i\|Tx_i\|^p\leq C^p\int\sum_i|f(x_i)|^p\,d\mu(f)\leq C^pw_p(x_1,\dots,x_n)^p$.

(1)$\Rightarrow$(2) The space $B_{X^*}$ is compact ({prf:ref}`thm-banach-alaoglu`). Let $E$ be the space of continuous functions $h\colon
B_{X^*}\to\mathbb{R}$ with the supremum norm. For a finite family $x=(x_1,\dots,x_n)$ in $X$ let

$$
g_x(f)=\sum_{i=1}^n\bigl(\|Tx_i\|^p-C^p|f(x_i)|^p\bigr).
$$

Then $g_x\in E$. The function $f\mapsto\sum_i|f(x_i)|^p$ attains its supremum $w_p(x_1,\dots,x_n)^p$, so (1) says that $g_x(f)\leq0$ for
some $f$. Let $A$ be the set of all functions $g_x$. It is convex, because for $0\leq t\leq1$ the function $tg_x+(1-t)g_y$ belongs to the
family that consists of the vectors $t^{1/p}x_i$ and $(1-t)^{1/p}y_j$. The set $B$ of functions $h\in E$ with $h(f)>0$ for all $f$ is convex
and open, since $B_{X^*}$ is compact, and it is disjoint from $A$. By {prf:ref}`thm-separation`(1) there are a continuous linear functional
$\Phi\neq0$ on $E$ and $\alpha\in\mathbb{R}$ with $\Phi\leq\alpha$ on $A$ and $\Phi\geq\alpha$ on $B$. Since $0\in A$, $\alpha\geq0$. Since
$B$ contains the constants $\varepsilon>0$, $\alpha\leq0$. So $\alpha=0$. If $h\geq0$, then
$\Phi(h)=\lim_{\varepsilon\to0}\Phi(h+\varepsilon)\geq0$. Hence $\Phi$ is positive, and $|\Phi(h)|\leq\Phi(1)\|h\|$ for $h\in E$, so
$\Phi(1)>0$. We may assume that $\Phi(1)=1$. By the Riesz–Markov–Kakutani theorem ({prf:ref}`thm-riesz-markov-kakutani`) there is a regular
Borel measure $\mu$ with $\Phi(h)=\int h\,d\mu$ for all $h\in E$, and $\mu$ is a probability measure. For a single vector $x$ the inequality
$\Phi(g_x)\leq0$ is the inequality in (2).

(2)$\Leftrightarrow$(3) The integral in (2) is $\|Jx\|_p^p$, and $\|Jx\|_p\leq\|x\|$. So (3) implies (2). If (2) holds, then $\|Tx\|\leq C\|Jx\|_p$ for all $x$. So $Jx\mapsto Tx$ is a well-defined linear map from $J(X)$ to $Y$ of norm at most $C$. It extends to the closure
of $J(X)$ with the same norm, since $Y$ is complete (compare {prf:ref}`prop-completion-extension`).
:::

:::{prf:corollary} Dvoretzky–Rogers theorem
:label: cor-dvoretzky-rogers

Let $X$ be an infinite-dimensional Banach space over $\mathbb{F}$.

1. The identity operator of $X$ is not absolutely $p$-summing for any $p$ with $1\leq p<\infty$. In particular, it is not absolutely
   summing.
1. There is an unconditionally convergent series $\sum_nx_n$ in $X$ with $\sum_n\|x_n\|=\infty$.
:::

:::{prf:proof}
(1) Suppose that the identity operator of $X$ is absolutely $p$-summing. By {prf:ref}`prop-absolutely-summing-operators`(4) we may enlarge
$p$ and assume that $p>1$. By {prf:ref}`thm-pietsch-domination` there are $C\geq0$ and a regular Borel probability measure $\mu$ on
$B_{X^*}$, with the weak* topology, such that

$$
\|x\|\leq C\Bigl(\int_{B_{X^*}}|f(x)|^p\,d\mu(f)\Bigr)^{1/p}=C\,\|Jx\|_p\qquad\text{for all }x\in X,
$$

where $J\colon X\to L^p(\mu)$ is the operator with $(Jx)(f)=f(x)$ and $\|Jx\|_p\leq\|x\|$. So $J$ is an isomorphism of $X$ onto the subspace
$J(X)$ of $L^p(\mu)$. This subspace is complete, and hence closed. The space $L^p(\mu)$ is reflexive because $1<p<\infty$
({prf:ref}`ex-reflexive-spaces`), and so $X$ is reflexive by {prf:ref}`prop-reflexive-permanence`.

Let $(x_n)$ be a sequence in $B_X$. By {prf:ref}`thm-eberlein-smulian` it has a subsequence $(x_{n_k})$ that converges weakly to some $x\in
X$, and $\|x\|\leq1$ by {prf:ref}`prop-weak-convergence`. So the functions $f\mapsto|f(x_{n_k}-x)|^p$ on $B_{X^*}$ tend to $0$ at every
point $f$, and they are bounded by the constant $2^p$. By the dominated convergence theorem ({prf:ref}`thm-dominated-convergence`) their
integrals with respect to $\mu$ tend to $0$, and the inequality above gives $\|x_{n_k}-x\|\to0$. So every sequence in $B_X$ has a
subsequence that converges in norm to a point of $B_X$, and $B_X$ is compact ({prf:ref}`thm-compact-metric-spaces`). By Riesz's theorem
({prf:ref}`thm-riesz-compact-ball`) $X$ is finite-dimensional, a contradiction.

(2) By (1) the identity operator of $X$ is not absolutely summing. So the claim is {prf:ref}`prop-absolutely-summing-operators`(5) for this
operator.
:::

The identity operator of a finite-dimensional space has finite rank, and so it is absolutely $p$-summing for all $p$
({prf:ref}`prop-absolutely-summing-operators`(3)). Hence a Banach space is finite-dimensional if and only if every unconditionally
convergent series in it converges absolutely. In $\ell^2$ the series $\sum_n\frac1ne_n$, where the $e_n$ are the unit vectors, converges
unconditionally but not absolutely.

:::{prf:theorem} Grothendieck's inequality
:label: thm-grothendieck-inequality

There is a constant $C$ with the following property. Let $(a_{ij})$ be an $m\times n$ matrix over $\mathbb{F}$ with

$$
\Bigl|\sum_{i=1}^m\sum_{j=1}^na_{ij}s_it_j\Bigr|\leq1\qquad\text{for all }s_i,t_j\in\mathbb{F}\text{ with }|s_i|\leq1\text{ and }|t_j|\leq1.
$$

Then

$$
\Bigl|\sum_{i=1}^m\sum_{j=1}^na_{ij}\langle u_i,v_j\rangle\Bigr|\leq C
$$

for all vectors $u_1,\dots,u_m,v_1,\dots,v_n$ of norm at most $1$ in a Hilbert space over $\mathbb{F}$.
:::

:::{prf:proof}
We show this for $C=6$. Fix the matrix, and let $\Gamma$ be the supremum of the numbers $|\sum_{i,j}a_{ij}\langle u_i,v_j\rangle|$ over all
Hilbert spaces over $\mathbb{F}$ and all vectors $u_i$ and $v_j$ of norm at most $1$. Then $\Gamma\leq\sum_{i,j}|a_{ij}|<\infty$. Let such
vectors be given. They lie in a subspace of finite dimension, so we may assume that they are elements of $\mathbb{F}^N$ with the usual inner
product. Let $\Omega=\{-1,1\}^N$ with the uniform probability measure, let $\varepsilon_l\colon\Omega\to\{-1,1\}$ be the coordinates, and
write $\mathbb{E}$ for the mean value over $\Omega$. For $u\in\mathbb{F}^N$ let $X_u=\sum_lu_l\varepsilon_l$. Since
$\mathbb{E}(\varepsilon_k\varepsilon_l)=0$ for $k\neq l$, we have $\langle X_u,X_v\rangle=\mathbb{E}(X_u\overline{X_v})=\langle u,v\rangle$
in the Hilbert space $L^2(\Omega)$. In the expansion of $|X_u|^4$ only those products of four coordinates have a mean value different from
$0$ in which the indices are equal in pairs. This gives

$$
\mathbb{E}|X_u|^4=2\Bigl(\sum_l|u_l|^2\Bigr)^2+\Bigl|\sum_lu_l^2\Bigr|^2-2\sum_l|u_l|^4\leq3\|u\|^4.
$$

Let $M=\sqrt3$. For $z\in\mathbb{F}$ let $z'=z$ if $|z|\leq M$, and $z'=Mz/|z|$ otherwise. Then $|z-z'|\leq|z|^2/(4M)$, because
$(|z|-2M)^2\geq0$. So for $\|u\|\leq1$ the function $X_u'$ with values $X_u(\omega)'$ satisfies

$$
\|X_u-X_u'\|_2^2\leq\frac{\mathbb{E}|X_u|^4}{16M^2}\leq\frac1{16},\qquad\|X_u'\|_2\leq\|X_u\|_2\leq1.
$$

We have

$$
\langle u_i,v_j\rangle=\langle X_{u_i}',X_{v_j}'\rangle+\langle X_{u_i}-X_{u_i}',X_{v_j}'\rangle+\langle X_{u_i},X_{v_j}-X_{v_j}'\rangle.
$$

Multiply by $a_{ij}$ and sum over $i$ and $j$. The first sum is the mean value of $\sum_{i,j}a_{ij}X_{u_i}'\overline{X_{v_j}'}$, and by
hypothesis the modulus of this function is at most $M^2=3$. By the definition of $\Gamma$ the second and the third sum have modulus at most
$\frac14\Gamma$. So $|\sum_{i,j}a_{ij}\langle u_i,v_j\rangle|\leq3+\frac12\Gamma$. Take the supremum to get $\Gamma\leq3+\frac12\Gamma$,
that is, $\Gamma\leq6$.
:::

The least constant $C$ is called *Grothendieck's constant* for the field $\mathbb{F}$. The proof shows that it is at most $6$.

:::{prf:theorem} Operators from $L^1$ to a Hilbert space
:label: thm-grothendieck-summing

There is a constant $C$ such that, for every measure space $(\Omega,\mathcal{A},\mu)$ and every Hilbert space $H$ over $\mathbb{F}$, every operator $T\in B(L^1(\mu),H)$ is absolutely summing with $\pi_1(T)\leq C\|T\|$.
:::

:::{prf:proof}
Let $C$ be the constant of {prf:ref}`thm-grothendieck-inequality`. We may assume that $\|T\|\leq1$. Let $f_1,\dots,f_m\in L^1(\mu)$. We have
to show that $\sum_i\|Tf_i\|\leq C\,w_1(f_1,\dots,f_m)$. If $\|f_i-g_i\|_1\leq\delta$ for all $i$, then the two sides change by at most
$m\delta$ and $Cm\delta$ when $f_i$ is replaced by $g_i$. So by {prf:ref}`thm-density-simple-functions`(1) we may assume that the $f_i$ are
linear combinations of functions $1_A$ with $\mu(A)<\infty$. Then there are disjoint measurable sets $A_1,\dots,A_n$ with
$0<\mu(A_j)<\infty$ and numbers $c_{ij}\in\mathbb{F}$ with $f_i=\sum_jc_{ij}b_j$, where $b_j=\mu(A_j)^{-1}1_{A_j}$. Let
$t_1,\dots,t_n\in\mathbb{F}$ with $|t_j|\leq1$, and let $g=\sum_jt_j1_{A_j}$. The functional $f\mapsto\int fg\,d\mu$ on $L^1(\mu)$ has norm
at most $1$, and its value at $f_i$ is $\sum_jc_{ij}t_j$. So for $s_i\in\mathbb{F}$ with $|s_i|\leq1$,

$$
\Bigl|\sum_{i,j}c_{ij}s_it_j\Bigr|\leq\sum_i\Bigl|\sum_jc_{ij}t_j\Bigr|\leq w_1(f_1,\dots,f_m).
$$

For every $i$ there is a vector $u_i\in H$ of norm at most $1$ with $\|Tf_i\|=\langle Tf_i,u_i\rangle=\sum_jc_{ij}\langle Tb_j,u_i\rangle$.
Since $\|Tb_j\|\leq\|b_j\|_1=1$, {prf:ref}`thm-grothendieck-inequality`, applied to the transpose of the matrix $(c_{ij})$, gives
$\sum_i\|Tf_i\|\leq C\,w_1(f_1,\dots,f_m)$.
:::

:::{prf:definition} $s$-number sequences
:label: def-s-numbers

An *$s$-number sequence* $\sigma$ assigns to every operator $T$ between Banach spaces over $\mathbb{F}$ a sequence $(\sigma_n(T))_{n\geq1}$ of real numbers such that the following hold for all $n\geq1$, $S,T\in B(X,Y)$, $R\in B(Y,Z)$, and $Q\in B(W,X)$.

1. $\|T\|=\sigma_1(T)\geq\sigma_2(T)\geq\dots\geq0$.
1. $\sigma_n(S+T)\leq\sigma_n(S)+\|T\|$.
1. $\sigma_n(RTQ)\leq\|R\|\,\sigma_n(T)\,\|Q\|$.
1. $\sigma_n(T)=0$ if the rank of $T$ is less than $n$.
1. $\sigma_n(I)=1$ for the identity $I$ of the Hilbert space $\mathbb{F}^n$.
:::

:::{prf:theorem} Approximation numbers among the $s$-numbers
:label: thm-s-numbers

1. The approximation numbers $(a_n)$ are an $s$-number sequence, and $\sigma_n(T)\leq a_n(T)$ for every $s$-number sequence $\sigma$, every operator $T$ between Banach spaces, and all $n\geq1$.
1. If $T$ is an operator between Hilbert spaces, then $\sigma_n(T)=a_n(T)$ for every $s$-number sequence $\sigma$ and all $n\geq1$.
:::

:::{prf:proof}
(1) {prf:ref}`prop-approximation-numbers` contains the properties (1) to (5) for the approximation numbers. If $A\in B(X,Y)$ has rank less than $n$, then $\sigma_n(T)\leq\sigma_n(A)+\|T-A\|=\|T-A\|$. Take the infimum over $A$.

(2) Let $T\in B(H,K)$ for Hilbert spaces $H$ and $K$, and let $0<c<a_n(T)$. By {prf:ref}`thm-singular-values-min-max`(2) there is an $n$-dimensional subspace $M$ of $H$ with $\|Tx\|\geq c\|x\|$ for all $x\in M$. So $T$ maps $M$ bijectively onto $T(M)$, and the inverse map
$U\colon T(M)\to M$ has norm at most $1/c$. Let $V\colon\mathbb{F}^n\to H$ be a linear isometry with image $M$, and let $P\in B(K)$ be the orthogonal projection onto $T(M)$. Then $Ry=V^{-1}UPy$ defines an operator $R\in B(K,\mathbb{F}^n)$ with $\|R\|\leq1/c$, and $RTV$ is the
identity of $\mathbb{F}^n$. So $1=\sigma_n(RTV)\leq\sigma_n(T)/c$. Hence $\sigma_n(T)\geq c$ for every $c<a_n(T)$, and (1) gives equality.
:::

:::{prf:definition} Gelfand numbers and Kolmogorov numbers
:label: def-gelfand-kolmogorov-numbers

Let $T\in B(X,Y)$ and $n\geq1$. The $n$-th *Gelfand number* of $T$ is

$$
c_n(T)=\inf\{\|T|_M\|:M\subseteq X\text{ a closed subspace of codimension less than }n\},
$$

and the $n$-th *Kolmogorov number* of $T$ is

$$
d_n(T)=\inf\{\|Q_VT\|:V\subseteq Y\text{ a subspace of dimension less than }n\},
$$

where $Q_V\colon Y\to Y/V$ is the quotient map. So $\|Q_VT\|$ is the supremum of the distances from the points of $T(B_X)$ to $V$.
:::

:::{prf:proposition} Properties of Gelfand and Kolmogorov numbers
:label: prop-gelfand-kolmogorov-numbers

1. $(c_n)$ and $(d_n)$ are $s$-number sequences. So $c_n(T)\leq a_n(T)$ and $d_n(T)\leq a_n(T)$ for every operator $T$ between Banach spaces, with equality if the spaces are Hilbert spaces.
1. For $T\in B(X,Y)$ the following are equivalent: $T$ is compact; $c_n(T)\to0$ for $n\to\infty$; $d_n(T)\to0$ for $n\to\infty$.
:::

:::{prf:proof}
(1) In both cases the properties (1) and (2) of {prf:ref}`def-s-numbers` follow from the definition with $M=X$ and $V=0$ for $n=1$. For (3) let $T\in B(X,Y)$, $R\in B(Y,Z)$, and $Q\in B(W,X)$. If $M\subseteq X$ is closed with codimension less than $n$, then so is $Q^{-1}(M)$ in $W$, and
$\|RTQ|_{Q^{-1}(M)}\|\leq\|R\|\|T|_M\|\|Q\|$. If $V\subseteq Y$ has dimension less than $n$, then so has $R(V)$, and the distance from $RTQw$ to $R(V)$ is at most $\|R\|$ times the distance from $TQw$ to $V$. So $\|Q_{R(V)}RTQ\|\leq\|R\|\|Q_VT\|\|Q\|$. If $T$ has rank less than $n$, take
$M=\ker T$ and $V=T(X)$ to get (4). A subspace $M$ of $\mathbb{F}^n$ of codimension less than $n$ contains a unit vector, and for a subspace $V$ of dimension less than $n$ there is a unit vector orthogonal to $V$, whose distance to $V$ is $1$. This proves (5). The last claim follows from
{prf:ref}`thm-s-numbers`.

(2) Recall that $T$ is compact if and only if $T(B_X)$ is totally bounded, since $Y$ is complete ({prf:ref}`cor-compact-closure-complete`).

Let $T$ be compact and $\varepsilon>0$. There are $y_1,\dots,y_m\in Y$ such that every point of $T(B_X)$ has distance at most $\varepsilon$ from some $y_i$. For the span $V$ of $y_1,\dots,y_m$ we get $\|Q_VT\|\leq\varepsilon$, so $d_n(T)\leq\varepsilon$ for $n>m$. Choose $g_i\in Y^*$ with
$\|g_i\|\leq1$ and $g_i(y_i)=\|y_i\|$ ({prf:ref}`thm-hahn-banach`), and let $M$ be the set of $x\in X$ with $g_i(Tx)=0$ for all $i$. This is a closed subspace of codimension at most $m$. Let $x\in M$ with $\|x\|\leq1$, and choose $i$ with $\|Tx-y_i\|\leq\varepsilon$. Then
$\|y_i\|=g_i(y_i-Tx)\leq\varepsilon$, and so $\|Tx\|\leq2\varepsilon$. Hence $c_n(T)\leq2\varepsilon$ for $n>m$.

Now suppose that $d_n(T)\to0$, and let $\varepsilon>0$. There is a finite-dimensional subspace $V$ of $Y$ such that for every $x\in B_X$ there is $v_x\in V$ with $\|Tx-v_x\|<\varepsilon$. The set of the vectors $v_x$ is bounded in $V$, so it is totally bounded
({prf:ref}`thm-finite-dimensional-norms`). Hence finitely many balls of radius $2\varepsilon$ cover $T(B_X)$.

Finally suppose that $c_n(T)\to0$, and let $\varepsilon>0$. There is a closed subspace $M$ of finite codimension in $X$ with $\|T|_M\|<\varepsilon$. Let $0<\delta\leq1$ with $\delta\|T\|\leq\varepsilon$. The image of $B_X$ in the finite-dimensional space $X/M$ is bounded, so it is totally bounded. So there are
$x_1,\dots,x_m\in B_X$ such that for every $x\in B_X$ there are $i\leq m$ and $z\in M$ with $\|x-x_i-z\|<\delta$. Then $\|z\|\leq3$ and
$\|Tx-Tx_i\|\leq\|T\|\delta+\|Tz\|\leq4\varepsilon$. So $T(B_X)$ is totally bounded.
:::

% history

Nuclear operators were introduced in the early 1950s. Grothendieck was looking for an abstract
version of Schwartz's kernel theorem, and this explains the name. Grothendieck and Ruston also
extended Fredholm's theory of determinants to Banach spaces, and for this they needed operators
with a trace. On a general Banach space a nuclear operator need not have a trace, as follows from
Enflo's negative solution of the approximation problem (2.3, pp. 449–450 of
{cite}`DiestelJarchowPietsch2001`). For Hilbert spaces {prf:ref}`thm-nuclear-trace-class` is
contained in Weidmann's book (Theorem 7.12, p. 176 of {cite}`Weidmann1980`).

Absolutely summing operators go back to Grothendieck. The class of absolutely $p$-summing
operators was studied by Pietsch, who proved the domination theorem (5.2 and 5.3, pp. 459–460 of
{cite}`DiestelJarchowPietsch2001`). {prf:ref}`thm-grothendieck-inequality` and
{prf:ref}`thm-grothendieck-summing` are due to Grothendieck (Sections 8.1 and 8.3 of
{cite}`AlbiacKalton2006`). His constant is smaller for complex scalars than for real scalars (p.
198 of {cite}`AlbiacKalton2006`). Albiac and Kalton prove the inequality for real scalars with
Gaussian random variables and truncation (Theorem 8.1.1, pp. 196–198 of {cite}`AlbiacKalton2006`).
The proof on this page is a variant of theirs for both scalar fields, with random signs. Albiac
and Kalton also explain the relation to unconditional convergence and to the theorem of Dvoretzky
and Rogers (Section 8.2 of {cite}`AlbiacKalton2006`).

In the Scottish Book (Problem 122) Mazur and Orlicz asked whether every infinite-dimensional Banach space contains a series that converges
unconditionally but not absolutely. Dvoretzky and Rogers gave the positive answer in 1950 {cite:p}`DvoretzkyRogers1950`; see (5.1, p. 458 of
{cite}`DiestelJarchowPietsch2001`). Their proof is geometric and older than the theory of absolutely summing operators (p. 211 of
{cite}`AlbiacKalton2006`). Grothendieck soon found a different proof, and the proof with Pietsch's theorem on this page follows the one that
Diestel gives on the model of Grothendieck's ideas (Chapter VI, pp. 58–62 of {cite}`Diestel1984`).

The approximation numbers were defined by Pietsch, on the model of approximation theory (3.1, p.
452 of {cite}`DiestelJarchowPietsch2001`). He also developed the axiomatic theory of $s$-numbers
in the 1970s. His original axioms contained a stronger normalisation than that of
{prf:ref}`def-s-numbers`; it was weakened later. Schmidt had introduced the singular numbers for
Hilbert spaces in 1907, and most of the other numbers were known in the 1960s as widths (Sections
1 and 2 of {cite}`Ullrich2024`).

% formalisation-note

The links on this page point to Tau Ceti, by the Tau Ceti contributors, to the files in the directory `TauCeti/Analysis/Normed/Operator`, in
particular `Nuclear.lean` and the directories `AbsolutelySumming` and `SNumbers`, and, for Grothendieck's inequality, to the file
`TauCeti/Analysis/Matrix/Grothendieck.lean`. There the norm $\pi_p$ is called `summingENorm` and has values in $[0,\infty]$, and all
sequences of numbers begin with the index $0$. The Dvoretzky–Rogers theorem was not found in Mathlib or in Tau Ceti; the file
`TauCeti/Analysis/InnerProductSpace/DvoretzkyRogers.lean` contains the geometric lemma of the same name, on ellipsoids of maximal volume.
