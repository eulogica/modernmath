(sec-parts-of-the-spectrum)=
# Parts of the spectrum

A number $\lambda$ lies in the spectrum of an operator $T$ on a Banach space if $\lambda-T$ has no bounded inverse. There are several
reasons for this: $\lambda$ can be an eigenvalue, the range of $\lambda-T$ can fail to be dense, or the range can be dense without being
the whole space. The spectrum is divided into parts accordingly. A square matrix has only eigenvalues in its spectrum. The right shift
$(x_0,x_1,\dots)\mapsto(0,x_0,x_1,\dots)$ on $\ell^2$ has no eigenvalues, and its spectrum is the closed unit disc.

This page contains the following statements.

* {prf:ref}`def-parts-of-the-spectrum`: point, continuous, and residual spectrum.
* {prf:ref}`def-approximate-point-spectrum`: approximate point spectrum and compression spectrum.
* {prf:ref}`prop-decomposition-of-the-spectrum`: how these sets make up the spectrum.
* {prf:ref}`thm-boundary-of-the-spectrum`: the approximate point spectrum is closed and contains the boundary of the spectrum.
* {prf:ref}`prop-spectrum-of-the-adjoint`: the parts of the spectrum of the adjoint.
* {prf:ref}`prop-spectrum-normal-operators`: normal and self-adjoint operators have no residual spectrum.
* {prf:ref}`thm-polynomials-parts-spectrum`: the parts of the spectrum of a polynomial in $T$.
* {prf:ref}`ex-parts-spectrum-shifts`: the two shifts on $\ell^p$.
* {prf:ref}`ex-parts-spectrum-multiplication`: multiplication operators and the essential range.
* {prf:ref}`ex-parts-spectrum-volterra`: the Volterra operator.
* {prf:ref}`ex-parts-spectrum-differentiation`: differentiation on an interval with several boundary conditions.

Throughout, $X$ is a Banach space over $\mathbb{F}$, and $T$ is a closed partially defined operator on $X$ with the domain $D(T)$
({prf:ref}`def-closed-operator`). Every operator in $B(X)$ is closed, with the domain $X$. For $\lambda\in\mathbb{F}$ we write
$\lambda-T$ for the operator $\lambda I-T$ on $D(T)$, which is closed as well. By {prf:ref}`prop-partially-defined-resolvent`(1),
$\lambda$ lies in the resolvent set $\rho(T)$ ({prf:ref}`def-partially-defined-resolvent`) if and only if $\lambda-T$ is a bijective
map of $D(T)$ onto $X$, and then $R(\lambda,T)=(\lambda-T)^{-1}\in B(X)$. For $T\in B(X)$ the set $\rho(T)$ and the spectrum
$\sigma(T)=\mathbb{F}\setminus\rho(T)$ are those of {prf:ref}`def-operator-spectrum`.

:::{prf:definition} Point, continuous, and residual spectrum
:label: def-parts-of-the-spectrum

Let $\lambda\in\mathbb{F}$.

1. The number $\lambda$ is an *eigenvalue* of $T$ if $\lambda-T$ is not injective. The set $\sigma_p(T)$ of the eigenvalues is the
   *point spectrum* of $T$, and the vectors $x\neq0$ in $D(T)$ with $Tx=\lambda x$ are the *eigenvectors* for $\lambda$.
1. The number $\lambda$ belongs to the *continuous spectrum* $\sigma_c(T)$ of $T$ if $\lambda-T$ is injective and its range is
   dense in $X$ and different from $X$.
1. The number $\lambda$ belongs to the *residual spectrum* $\sigma_r(T)$ of $T$ if $\lambda-T$ is injective and its range is not
   dense in $X$.
:::

:::{prf:definition} Approximate point spectrum and compression spectrum
:label: def-approximate-point-spectrum

Let $\lambda\in\mathbb{F}$.

1. The number $\lambda$ belongs to the *approximate point spectrum* $\sigma_{ap}(T)$ of $T$ if there are $x_n\in D(T)$ with
   $\|x_n\|=1$ for all $n\geq1$ and $\lambda x_n-Tx_n\to0$. Such a sequence is a sequence of *approximate eigenvectors* for $\lambda$.
1. The number $\lambda$ belongs to the *compression spectrum* $\sigma_{com}(T)$ of $T$ if the range of $\lambda-T$ is not dense
   in $X$.
:::

:::{prf:proposition} Decomposition of the spectrum
:label: prop-decomposition-of-the-spectrum

1. The spectrum $\sigma(T)$ is the union of the pairwise disjoint sets $\sigma_p(T)$, $\sigma_c(T)$, and $\sigma_r(T)$. A number
   $\lambda$ belongs to $\sigma_c(T)$ if and only if $\lambda-T$ is injective and its range is dense in $X$ and not closed.
1. For $\lambda\in\mathbb{F}$ the following are equivalent: $\lambda\notin\sigma_{ap}(T)$; there is $c>0$ with
   $\|(\lambda-T)x\|\geq c\|x\|$ for all $x\in D(T)$; the operator $\lambda-T$ is injective and its range is closed.
1. We have $\sigma_p(T)\cup\sigma_c(T)\subseteq\sigma_{ap}(T)$, $\sigma_r(T)=\sigma_{com}(T)\setminus\sigma_p(T)$, and
   $\sigma(T)=\sigma_{ap}(T)\cup\sigma_{com}(T)$.
1. If $X$ has finite dimension and $D(T)=X$, then $\sigma(T)=\sigma_p(T)$.
:::

:::{prf:proof}
(1) A number $\lambda$ belongs to $\sigma(T)$ if and only if $\lambda-T$ is not injective or not onto. If $\lambda-T$ is injective and not
onto, then its range is either dense or not dense. This proves the first claim. A dense subspace of $X$ is closed if and only if it is
equal to $X$. This proves the second one.

(2) Suppose that there is no $c$ as in the second condition. Then for every $n\geq1$ there is $y_n\in D(T)$ with
$\|(\lambda-T)y_n\|<\|y_n\|/n$. So $y_n\neq0$, and the vectors $y_n/\|y_n\|$ are approximate eigenvectors for $\lambda$. Hence
$\lambda\in\sigma_{ap}(T)$.

Now let $c$ be as in the second condition. Then $\lambda-T$ is injective. Let $x_n\in D(T)$ with $(\lambda-T)x_n\to y$. Then
$\|x_n-x_m\|\leq c^{-1}\|(\lambda-T)(x_n-x_m)\|$, so $(x_n)$ is a Cauchy sequence. It converges to some $x\in X$. Since $\lambda-T$ is closed,
$x\in D(T)$ and $(\lambda-T)x=y$. So the range is closed.

Finally, let $\lambda-T$ be injective with the closed range $R$. Then $R$ is a Banach space. The inverse map from $R$ to $X$ is linear, and
its graph is closed because $\lambda-T$ is closed. By {prf:ref}`thm-closed-graph` it is bounded. So there is $C$ with
$\|x\|\leq C\|(\lambda-T)x\|$ for all $x\in D(T)$, and there are no approximate eigenvectors for $\lambda$.

(3) If $\lambda\in\sigma_p(T)\cup\sigma_c(T)$, then by (1) $\lambda-T$ is not injective or its range is not closed, so
$\lambda\in\sigma_{ap}(T)$ by (2). The second claim repeats the definitions. By (1) it follows that
$\sigma(T)\subseteq\sigma_{ap}(T)\cup\sigma_{com}(T)$. If $\lambda\in\rho(T)$, then $\lambda-T$ is injective and its range is $X$, so by (2)
$\lambda$ belongs neither to $\sigma_{ap}(T)$ nor to $\sigma_{com}(T)$.

(4) An injective linear map of a space of finite dimension to itself is bijective.
:::

:::{prf:theorem} The boundary of the spectrum
:label: thm-boundary-of-the-spectrum

1. If $\|(\lambda-T)x\|\geq c\|x\|$ for all $x\in D(T)$ and some $c>0$, then no $\mu\in\mathbb{F}$ with $|\mu-\lambda|<c$ belongs to
   $\sigma_{ap}(T)$. In particular $\sigma_{ap}(T)$ is a closed subset of $\mathbb{F}$.
1. The boundary of $\sigma(T)$ in $\mathbb{F}$ is contained in $\sigma_{ap}(T)$.
1. The set $\sigma(T)\setminus\sigma_{ap}(T)$ is open in $\mathbb{F}$, and it is contained in $\sigma_r(T)$.
1. If $T\in B(X)$ and $\sigma(T)\neq\emptyset$, then $\sigma_{ap}(T)\neq\emptyset$. In particular $\sigma_{ap}(T)\neq\emptyset$ if
   $\mathbb{F}=\mathbb{C}$, $X\neq\{0\}$, and $T\in B(X)$.
:::

:::{prf:proof}
(1) For $x\in D(T)$ we have $\|(\mu-T)x\|\geq\|(\lambda-T)x\|-|\mu-\lambda|\,\|x\|\geq(c-|\mu-\lambda|)\|x\|$. So
$\mu\notin\sigma_{ap}(T)$ by {prf:ref}`prop-decomposition-of-the-spectrum`(2). By the same proposition every point outside
$\sigma_{ap}(T)$ has such a constant $c$, so the complement of $\sigma_{ap}(T)$ is open.

(2) Let $\lambda$ be a boundary point of $\sigma(T)$. The set $\rho(T)$ is open by {prf:ref}`prop-partially-defined-resolvent`(4), so
$\lambda\in\sigma(T)$, and there are $\lambda_n\in\rho(T)$ with $\lambda_n\to\lambda$. The same proposition gives
$|\lambda-\lambda_n|\,\|R(\lambda_n,T)\|\geq1$, since otherwise $\lambda\in\rho(T)$. Hence $\|R(\lambda_n,T)\|\to\infty$. We choose
$y_n\in X$ with $\|y_n\|=1$ and $\|R(\lambda_n,T)y_n\|\geq\tfrac12\|R(\lambda_n,T)\|$, and we put
$x_n=R(\lambda_n,T)y_n/\|R(\lambda_n,T)y_n\|$. Then $x_n\in D(T)$, $\|x_n\|=1$, and

$$
(\lambda-T)x_n=(\lambda-\lambda_n)x_n+\frac{y_n}{\|R(\lambda_n,T)y_n\|}\to0 .
$$

So $\lambda\in\sigma_{ap}(T)$.

(3) By (2) a point of $\sigma(T)\setminus\sigma_{ap}(T)$ is an interior point of $\sigma(T)$, and the complement of $\sigma_{ap}(T)$ is open
by (1). So the set is open. By {prf:ref}`prop-decomposition-of-the-spectrum`(3) it does not meet $\sigma_p(T)\cup\sigma_c(T)$.

(4) By {prf:ref}`prop-operator-spectrum-compact` the set $\sigma(T)$ is compact. A non-empty compact subset of $\mathbb{F}$ is not
open, because $\mathbb{F}$ is connected and not compact. So $\sigma(T)$ has a boundary point, and (2) applies. If $\mathbb{F}=\mathbb{C}$ and
$X\neq\{0\}$, then $\sigma(T)\neq\emptyset$ by {prf:ref}`thm-spectrum-compact`.
:::

For the next statement recall that the adjoint of $T\in B(X)$ is the operator $T'\in B(X^*)$ with $T'g=g\circ T$
({prf:ref}`def-adjoint`). A densely defined operator $T$ on a Hilbert space $H$ has the adjoint $T^*$ of
{prf:ref}`def-unbounded-adjoint`, which is a closed partially defined operator on $H$
({prf:ref}`thm-unbounded-adjoint-closed`). For $T\in B(H)$ it is the usual one ({prf:ref}`prop-unbounded-adjoint-bounded`).

:::{prf:proposition} The spectrum of the adjoint
:label: prop-spectrum-of-the-adjoint

1. Let $T\in B(X)$. Then $\sigma(T')=\sigma(T)$ and $\sigma_{com}(T)=\sigma_p(T')$. In particular
   $$
   \sigma_r(T)\subseteq\sigma_p(T')\subseteq\sigma_p(T)\cup\sigma_r(T).
   $$
1. Let $T$ be a closed densely defined operator on a Hilbert space $H$. Then $\sigma(T^*)=\{\bar\lambda:\lambda\in\sigma(T)\}$ and
   $\sigma_{com}(T)=\{\lambda:\bar\lambda\in\sigma_p(T^*)\}$, and $R(\bar\lambda,T^*)=R(\lambda,T)^*$ for $\lambda\in\rho(T)$. In particular
   $$
   \sigma_r(T)\subseteq\{\lambda:\bar\lambda\in\sigma_p(T^*)\}\subseteq\sigma_p(T)\cup\sigma_r(T).
   $$
:::

:::{prf:proof}
In both parts the inclusions follow from the formula for $\sigma_{com}(T)$ and from
$\sigma_r(T)=\sigma_{com}(T)\setminus\sigma_p(T)$ ({prf:ref}`prop-decomposition-of-the-spectrum`(3)).

(1) By {prf:ref}`prop-adjoint-properties` we have $(\lambda-T)'=\lambda-T'$, and the kernel of $\lambda-T'$ is the annihilator of the
range of $\lambda-T$. By {prf:ref}`prop-annihilators` this annihilator is $\{0\}$ if and only if the range is dense. This gives
$\sigma_{com}(T)=\sigma_p(T')$. If $\lambda\in\rho(T)$ and $S=R(\lambda,T)$, then $S'(\lambda-T')=((\lambda-T)S)'=I$ and
$(\lambda-T')S'=(S(\lambda-T))'=I$, so $\lambda\in\rho(T')$. Conversely, let $\lambda\in\rho(T')$. Then $\lambda\notin\sigma_p(T')$, so
$\lambda\notin\sigma_{com}(T)$. Let $x\in X$ with $x\neq0$. By {prf:ref}`thm-hahn-banach` there is $g\in X^*$ with $\|g\|=1$ and
$g(x)=\|x\|$. Let $h=R(\lambda,T')g$. Then $g=h\circ(\lambda-T)$, and so

$$
\|x\|=h((\lambda-T)x)\leq\|R(\lambda,T')\|\,\|(\lambda-T)x\| .
$$

So $\lambda\notin\sigma_{ap}(T)$, and $\lambda\in\rho(T)$ by {prf:ref}`prop-decomposition-of-the-spectrum`(3).

(2) A vector $y\in H$ is orthogonal to the range of $\lambda-T$ if and only if
$\langle Tx,y\rangle=\langle\lambda x,y\rangle=\langle x,\bar\lambda y\rangle$ for all $x\in D(T)$, that is, if and only if $y\in D(T^*)$ and
$T^*y=\bar\lambda y$. This gives the formula for $\sigma_{com}(T)$. Let $\lambda\in\rho(T)$ and $S=R(\lambda,T)$. For $y\in D(T^*)$ and
$x\in H$ we have $Sx\in D(T)$ and

$$
\langle x,S^*(\bar\lambda-T^*)y\rangle=\langle Sx,(\bar\lambda-T^*)y\rangle=\langle(\lambda-T)Sx,y\rangle=\langle x,y\rangle ,
$$

so $S^*(\bar\lambda-T^*)y=y$. For $y\in H$ and $x\in D(T)$ we have $\langle(\lambda-T)x,S^*y\rangle=\langle S(\lambda-T)x,y\rangle=\langle
x,y\rangle$, and so $\langle Tx,S^*y\rangle=\langle x,\bar\lambda S^*y-y\rangle$. Hence $S^*y\in D(T^*)$ and $(\bar\lambda-T^*)S^*y=y$. This
shows that $\bar\lambda\in\rho(T^*)$ and $R(\bar\lambda,T^*)=S^*$.

Conversely, let $\bar\lambda\in\rho(T^*)$ and $R=R(\bar\lambda,T^*)$. Then $\bar\lambda\notin\sigma_p(T^*)$, so $\lambda\notin\sigma_{com}(T)$.
For $x\in D(T)$ and $y\in H$ we have $\langle x,y\rangle=\langle x,(\bar\lambda-T^*)Ry\rangle=\langle(\lambda-T)x,Ry\rangle$. For $y=x$ this
gives $\|x\|^2\leq\|(\lambda-T)x\|\,\|R\|\,\|x\|$. So $\lambda\notin\sigma_{ap}(T)$, and $\lambda\in\rho(T)$ by
{prf:ref}`prop-decomposition-of-the-spectrum`(3).
:::

:::{prf:proposition} Normal and self-adjoint operators
:label: prop-spectrum-normal-operators

Let $H$ be a Hilbert space.

1. If $N\in B(H)$ is normal, then $\sigma_r(N)=\emptyset$ and $\sigma(N)=\sigma_{ap}(N)=\sigma_p(N)\cup\sigma_c(N)$.
1. If $A$ is a self-adjoint partially defined operator on $H$, then $\sigma_r(A)=\emptyset$,
   $\sigma(A)=\sigma_{ap}(A)=\sigma_p(A)\cup\sigma_c(A)$, and $\sigma(A)\subseteq\mathbb{R}$.
:::

:::{prf:proof}
By {prf:ref}`prop-decomposition-of-the-spectrum` it is enough to show that $\sigma_{com}\subseteq\sigma_p$ in both cases, and that
$\sigma(A)\subseteq\mathbb{R}$ in (2).

(1) Let $\lambda\in\mathbb{F}$. The operator $\lambda-N$ is normal, so by {prf:ref}`prop-normal-operators`(2) the orthogonal complement
of its range is its kernel. If the range is not dense, then the kernel is not $\{0\}$.

(2) The operator $A$ is closed ({prf:ref}`prop-self-adjoint-closed`). Let $\lambda=a+ib$ with $a,b\in\mathbb{R}$ and $b\neq0$; this case
occurs only for $\mathbb{F}=\mathbb{C}$. For $x\in D(A)$ the number $\langle(a-A)x,x\rangle$ is real, and so

$$
\|(\lambda-A)x\|^2=\|(a-A)x\|^2+2\operatorname{Re}\langle(a-A)x,ibx\rangle+b^2\|x\|^2=\|(a-A)x\|^2+b^2\|x\|^2 .
$$

So neither $\lambda$ nor, in the same way, $\bar\lambda$ belongs to $\sigma_{ap}(A)$. In particular
$\bar\lambda\notin\sigma_p(A)=\sigma_p(A^*)$, and $\lambda\notin\sigma_{com}(A)$ by {prf:ref}`prop-spectrum-of-the-adjoint`(2). Hence
$\lambda\in\rho(A)$. If $\lambda$ is real and $\lambda\in\sigma_{com}(A)$, then the same proposition gives
$\lambda\in\sigma_p(A^*)=\sigma_p(A)$.
:::

:::{prf:theorem} Polynomials in an operator
:label: thm-polynomials-parts-spectrum

Let $\mathbb{F}=\mathbb{C}$, let $T\in B(X)$, and let $p$ be a polynomial that is not constant.

1. We have $\sigma_p(p(T))=p(\sigma_p(T))$, $\sigma_{ap}(p(T))=p(\sigma_{ap}(T))$, and $\sigma_{com}(p(T))=p(\sigma_{com}(T))$.
1. We have $\sigma_c(p(T))\subseteq p(\sigma_c(T))$ and $\sigma_r(p(T))\subseteq p(\sigma_r(T))$.
:::

:::{prf:proof}
(1) Let $\mu\in\mathbb{C}$. Since $p$ is not constant, there are $c\neq0$, $k\geq1$, and $\lambda_1,\dots,\lambda_k\in\mathbb{C}$ with
$\mu-p(z)=c\prod_{i=1}^k(\lambda_i-z)$, and the $\lambda_i$ are the numbers $\lambda$ with $p(\lambda)=\mu$. So

$$
\mu-p(T)=c\prod_{i=1}^k(\lambda_i-T).
$$

We have to show that $\mu-p(T)$ is injective, or bounded below, or has dense range, if and only if each of the factors has this property; for
the approximate point spectrum see {prf:ref}`prop-decomposition-of-the-spectrum`(2). Let $A,B\in B(X)$ with $AB=BA$. If both are
injective, or bounded below, or have dense range, then so does $AB$; for the ranges note that $A$ maps the dense range of $B$ onto a dense
subset of the range of $A$. Conversely, if $AB=BA$ is injective, then so are $B$ and $A$. If $\|ABx\|\geq\varepsilon\|x\|$ for all $x$, then
$\varepsilon\|x\|\leq\|A\|\,\|Bx\|$, so $B$ is bounded below, and $A$ is so for the same reason. If $AB=BA$ has dense range, then so do $A$ and
$B$, because the range of $AB$ is contained in both ranges. The claim follows by induction on $k$.

(2) Let $\mu\in\sigma_r(p(T))$. By (1) there is $\lambda\in\sigma_{com}(T)$ with $p(\lambda)=\mu$, and
$\lambda\notin\sigma_p(T)$ because $\mu\notin\sigma_p(p(T))$. So $\lambda\in\sigma_r(T)$. Let $\mu\in\sigma_c(p(T))$. By (1) there is
$\lambda\in\sigma_{ap}(T)$ with $p(\lambda)=\mu$, and $\lambda$ belongs neither to $\sigma_p(T)$ nor to $\sigma_{com}(T)$. So
$\lambda\in\sigma_c(T)$ by {prf:ref}`prop-decomposition-of-the-spectrum`.
:::

:::{prf:example} Shift operators
:label: ex-parts-spectrum-shifts

Let $1\leq p\leq\infty$, and let $\ell^p$ consist of complex sequences $x=(x_0,x_1,\dots)$. The right shift $S$ and the left shift $L$ on
$\ell^p$ are

$$
Sx=(0,x_0,x_1,\dots),\qquad Lx=(x_1,x_2,x_3,\dots).
$$

Let $\mathbb{D}$ be the open unit disc, $\overline{\mathbb{D}}$ the closed one, and $\partial\mathbb{D}$ the unit circle.

1. We have $\sigma(L)=\sigma_{ap}(L)=\overline{\mathbb{D}}$. If $p<\infty$, then $\sigma_p(L)=\mathbb{D}$,
   $\sigma_c(L)=\partial\mathbb{D}$, and $\sigma_r(L)=\emptyset$. If $p=\infty$, then $\sigma_p(L)=\overline{\mathbb{D}}$.
1. We have $\sigma(S)=\overline{\mathbb{D}}$, $\sigma_{ap}(S)=\partial\mathbb{D}$, and $\sigma_p(S)=\emptyset$. If $1<p<\infty$, then
   $\sigma_r(S)=\mathbb{D}$ and $\sigma_c(S)=\partial\mathbb{D}$. If $p=1$ or $p=\infty$, then $\sigma_r(S)=\overline{\mathbb{D}}$.

Since $\|S\|=\|L\|=1$, both spectra are contained in $\overline{\mathbb{D}}$ ({prf:ref}`prop-operator-spectrum-compact`). We have
$Lx=\lambda x$ if and only if $x_n=\lambda^nx_0$ for all $n$, and the sequence $(\lambda^n)$ belongs to $\ell^p$ if and only if $|\lambda|<1$,
or $p=\infty$ and $|\lambda|=1$. This gives $\sigma_p(L)$. The set $\sigma_{ap}(L)$ is closed and contains $\sigma_p(L)\supseteq\mathbb{D}$, so
$\sigma_{ap}(L)=\sigma(L)=\overline{\mathbb{D}}$.

If $Sx=\lambda x$, then $\lambda x_0=0$ and $\lambda x_{n+1}=x_n$ for all $n$. For $\lambda=0$ this gives $x=0$ at once, and for
$\lambda\neq0$ it gives $x_0=0$ and then $x_n=0$ for all $n$. So $\sigma_p(S)=\emptyset$. Let $|\lambda|<1$. Then
$\|(\lambda-S)x\|\geq\|Sx\|-|\lambda|\,\|x\|=(1-|\lambda|)\|x\|$, so $\lambda\notin\sigma_{ap}(S)$. The bounded functional
$\varphi_\lambda(x)=\sum_n\lambda^nx_n$ satisfies $\varphi_\lambda(Sx)=\lambda\varphi_\lambda(x)$. So it vanishes on the range of $\lambda-S$,
and it is not $0$. Hence $\lambda\in\sigma_{com}(S)$, and $\mathbb{D}\subseteq\sigma_r(S)$. It follows that
$\sigma(S)=\overline{\mathbb{D}}$, because the spectrum is closed, and that $\sigma_{ap}(S)=\partial\mathbb{D}$ by
{prf:ref}`thm-boundary-of-the-spectrum`(2).

It remains to find the part to which a number $\lambda$ with $|\lambda|=1$ belongs. Let $p<\infty$ and $1/p+1/q=1$, with $q=\infty$ for $p=1$.
We identify $(\ell^p)^*$ with $\ell^q$ by the pairing $\sum_nx_ny_n$ ({prf:ref}`thm-sequence-space-duals`). Then $L'$ is the right shift on
$\ell^q$ and $S'$ is the left shift on $\ell^q$. The right shift has no eigenvalues, so $\sigma_{com}(L)=\emptyset$ by
{prf:ref}`prop-spectrum-of-the-adjoint`(1), and $\lambda\in\sigma_c(L)$. The number $\lambda$ is an eigenvalue of the left shift on
$\ell^q$ if and only if $q=\infty$. So $\lambda\in\sigma_r(S)$ for $p=1$, and $\lambda\in\sigma_c(S)$ for $1<p<\infty$.

Finally let $p=\infty$ and $y=(\lambda-S)x$ with $x\in\ell^\infty$. Then $\sum_{n=0}^N\lambda^ny_n=\lambda^{N+1}x_N$ for all $N$. So these sums
are bounded. If the sequence $z=(\bar\lambda^n)$ satisfied $\|y-z\|_\infty\leq\frac12$, then $\operatorname{Re}(\lambda^ny_n)\geq\frac12$ for
all $n$, and the sums would not be bounded. So the range of $\lambda-S$ is not dense, and $\lambda\in\sigma_r(S)$.
:::

:::{prf:example} Multiplication operators
:label: ex-parts-spectrum-multiplication

Let $(\Omega,\mu)$ be a measure space in which every measurable set of positive measure contains a measurable set of finite positive measure;
all $\sigma$-finite measure spaces have this property. Let $f\colon\Omega\to\mathbb{F}$ be measurable, and let $1\leq p\leq\infty$. The
multiplication operator $M_f$ on $L^p(\mu)$ is given by

$$
D(M_f)=\{u\in L^p(\mu):fu\in L^p(\mu)\},\qquad M_fu=fu.
$$

The *essential range* of $f$ is the set $E$ of the $\lambda\in\mathbb{F}$ such that $\{|f-\lambda|<\varepsilon\}$ has positive measure
for every $\varepsilon>0$.

1. The operator $M_f$ is closed, and $\sigma(M_f)=\sigma_{ap}(M_f)=E$.
1. A number $\lambda$ is an eigenvalue of $M_f$ if and only if $\{f=\lambda\}$ has positive measure.
1. If $p<\infty$, then $\sigma_r(M_f)=\emptyset$. If $p=\infty$, then $\sigma_c(M_f)=\emptyset$.

For instance, multiplication by the function $f(t)=t$ on $L^p([0,1])$ has the spectrum $[0,1]$ and no eigenvalues. For $p<\infty$ the spectrum
is continuous, and for $p=\infty$ it is residual.

If $u_n\to u$ and $fu_n\to v$ in $L^p(\mu)$, then a subsequence of $(u_n)$ and the corresponding one of $(fu_n)$ converge almost everywhere, so
$v=fu$. Hence $M_f$ is closed. If $\lambda\notin E$, then there is $\varepsilon>0$ with $|f-\lambda|\geq\varepsilon$ almost everywhere, and
$g=(\lambda-f)^{-1}$ is essentially bounded. For $v\in L^p(\mu)$ the functions $gv$ and $fgv=\lambda gv-v$ belong to $L^p(\mu)$. So $\lambda-M_f$
is onto, and it is injective because $\lambda-f\neq0$ almost everywhere. Hence $\lambda\in\rho(M_f)$. If $\lambda\in E$, then for $n\geq1$ there
is a set $A_n\subseteq\{|f-\lambda|<1/n\}$ of finite positive measure. The function $f$ is bounded on $A_n$. So
$u_n=1_{A_n}/\|1_{A_n}\|_p$ lies in $D(M_f)$, and $\|(\lambda-M_f)u_n\|_p\leq1/n$. This proves (1).

If $(\lambda-f)u=0$ almost everywhere and $u\neq0$, then $\{u\neq0\}$ has positive measure and is contained in $\{f=\lambda\}$ up to a null set.
Conversely, let $\{f=\lambda\}$ have positive measure, and let $A$ be a subset of finite positive measure. Then $1_A$ is an eigenvector for
$\lambda$. This proves (2).

For (3) let $\lambda\in E$ be such that $\{f=\lambda\}$ has measure $0$. First let $p<\infty$ and $v\in L^p(\mu)$. With
$B_n=\{|f-\lambda|\geq1/n\}$ the function $u_n=1_{B_n}(\lambda-f)^{-1}v$ belongs to $D(M_f)$, and $(\lambda-M_f)u_n=1_{B_n}v\to v$ by
dominated convergence. So $\lambda-M_f$ has dense range. Now let $p=\infty$ and $u\in D(M_f)$. We choose $\varepsilon>0$ with
$\varepsilon\|u\|_\infty<\frac12$. On the set $\{|f-\lambda|<\varepsilon\}$, which has positive measure, we have $|(\lambda-f)u|<\frac12$ almost
everywhere, so $\|(\lambda-f)u-1\|_\infty\geq\frac12$. Hence the range of $\lambda-M_f$ is not dense.
:::

:::{prf:example} The Volterra operator
:label: ex-parts-spectrum-volterra

Let $C_0=\{u\in C([0,1]):u(0)=0\}$, and let $X$ be one of the spaces $C([0,1])$, $C_0$, and $L^p([0,1])$ with $1\leq p\leq\infty$. The operator

$$
(Vu)(t)=\int_0^tu(s)\,ds
$$

on $X$ has the spectrum $\sigma(V)=\sigma_{ap}(V)=\{0\}$, and $0$ is not an eigenvalue. If $X$ is $C_0$ or $L^p([0,1])$ with $p<\infty$, then
$\sigma_c(V)=\{0\}$. If $X$ is $C([0,1])$ or $L^\infty([0,1])$, then $\sigma_r(V)=\{0\}$.

By induction on $n\geq1$ we get $|(V^nu)(t)|\leq\|u\|_1\,t^{n-1}/(n-1)!$. Since $\|u\|_1\leq\|u\|_X$ and $\|v\|_X\leq\|v\|_\infty$ on $[0,1]$, it
follows that $\|V^n\|\leq1/(n-1)!$ on $X$. So for $\lambda\neq0$ the series $\sum_{n\geq0}\lambda^{-n-1}V^n$ converges in $B(X)$, and its sum is
the inverse of $\lambda-V$. If $Vu=0$, then $u=0$ almost everywhere by {prf:ref}`thm-derivatives-of-indefinite-integrals`. So $V$ is
injective. All functions $Vu$ are continuous and vanish at $0$. In $C([0,1])$ and in $L^\infty([0,1])$ the space $C_0$ is a closed proper
subspace, so the range of $V$ is not dense, and $0\in\sigma_r(V)$. A singleton is its own boundary, so $\sigma_{ap}(V)=\{0\}$.

Let $X$ be $C_0$ or $L^p([0,1])$ with $p<\infty$. The range of $V$ is not $X$, because the functions in it are absolutely continuous. We show that
it is dense. The functions $u_n(t)=\min(nt,1)$ belong to $X$, and $\|Vu_n-V1\|_\infty\leq\|u_n-1\|_1\to0$. So the closure of the range contains
$V1$, and with it all functions $V(q+c)$ where $q$ is a polynomial with $q(0)=0$ and $c$ is a constant. These are the polynomials that vanish at
$0$. They are dense in $C_0$ by the Weierstrass approximation theorem, and $C_0$ is dense in $L^p([0,1])$ for $p<\infty$.
:::

:::{prf:example} Differentiation on an interval
:label: ex-parts-spectrum-differentiation

Let $1\leq p\leq\infty$, and let $X=L^p([0,1])$ with complex functions. Let $W$ be the space of the absolutely continuous functions
$u\colon[0,1]\to\mathbb{C}$ with $u'\in L^p([0,1])$. We consider the operators $u\mapsto u'$ with the following domains, where
$\theta\in\mathbb{C}\setminus\{0\}$:

$$
\begin{aligned}
D(A)&=W, & D(A_0)&=\{u\in W:u(0)=0\},\\
D(A_\theta)&=\{u\in W:u(1)=\theta u(0)\}, & D(A_{00})&=\{u\in W:u(0)=u(1)=0\}.
\end{aligned}
$$

These operators are closed, and their spectra are as follows.

1. $\sigma(A)=\sigma_p(A)=\mathbb{C}$.
1. $\sigma(A_0)=\emptyset$.
1. $\sigma(A_\theta)=\sigma_p(A_\theta)=\{\lambda\in\mathbb{C}:e^\lambda=\theta\}$, which is the set $\lambda_0+2\pi i\mathbb{Z}$ for every
   $\lambda_0$ with $e^{\lambda_0}=\theta$.
1. $\sigma(A_{00})=\sigma_r(A_{00})=\mathbb{C}$ and $\sigma_{ap}(A_{00})=\emptyset$.

So the spectrum of a closed operator can be empty, and a closed operator can have a non-empty spectrum without approximate eigenvalues. By
{prf:ref}`thm-boundary-of-the-spectrum`(4) neither can happen for an operator in $B(X)$.

To see that the operators are closed, let $u_n\in W$ with $u_n\to u$ and $u_n'\to v$ in $X$, and let $w_n(t)=\int_0^tu_n'(s)\,ds$ and
$w(t)=\int_0^tv(s)\,ds$. Then $w_n\to w$ uniformly, and $u_n=u_n(0)+w_n$ by {prf:ref}`thm-fundamental-theorem-absolutely-continuous`. So the
constants $u_n(0)=u_n-w_n$ converge in $X$, and hence they converge to a number $c$. It follows that $u_n\to c+w$ uniformly. So $u=c+w\in W$ and
$u'=v$ almost everywhere, and the boundary conditions pass to the limit.

Let $\lambda\in\mathbb{C}$ and $v\in X$. A function $u\in W$ satisfies $\lambda u-u'=v$ almost everywhere if and only if
$(e^{-\lambda t}u)'=-e^{-\lambda t}v$ almost everywhere, that is, if and only if

$$
u(t)=e^{\lambda t}\Bigl(c-\int_0^te^{-\lambda s}v(s)\,ds\Bigr)
$$

with $c=u(0)$. We put $J(v)=\int_0^1e^{-\lambda s}v(s)\,ds$.

For $v=0$ and $c=1$ we get an eigenvector $e^{\lambda t}$ of $A$. This proves (1). The condition $u(0)=0$ means $c=0$, so $\lambda-A_0$ is
bijective. This proves (2). The condition $u(1)=\theta u(0)$ means $(e^\lambda-\theta)c=e^\lambda J(v)$. If $e^\lambda\neq\theta$, there is exactly
one such $c$ for every $v$, and $\lambda\in\rho(A_\theta)$. If $e^\lambda=\theta$, then $e^{\lambda t}$ is an eigenvector. This proves (3). The
condition $u(0)=u(1)=0$ means $c=0$ and $J(v)=0$. So $\lambda-A_{00}$ is injective, and its range is the kernel of the bounded functional
$J\neq0$, which is closed and not dense. With {prf:ref}`prop-decomposition-of-the-spectrum`(2) this proves (4).
:::

% history

According to the historical note of Bourbaki, Hilbert used the words continuous spectrum and point
spectrum for the two parts that he found in the theory of bounded quadratic forms in infinitely
many variables, and the word spectrum for their union. The same note says that Wirtinger had used
the word spectrum in 1897 in work on differential equations with periodic coefficients (Historical
note, p. V.520 of {cite}`Bourbaki2023Spectral`). In the book of Hille and Phillips the complex
plane is divided into the resolvent set and the continuous, residual, and point spectra of an
operator (Definition 2.16.1 of {cite}`HillePhillips1957`), and three properties of $\lambda-T$ are
followed through the operational calculus: $\lambda$ is an eigenvalue, the range is not dense, or
there are approximate eigenvectors. The mapping theorem for these properties, of which
{prf:ref}`thm-polynomials-parts-spectrum`(1) is the case of polynomials, is presented there as
apparently new (Section 5.12 and Theorem 5.12.2 of {cite}`HillePhillips1957`). Rudin proves the
part on eigenvalues for holomorphic functions (Theorem 10.33 of {cite}`Rudin1991`).

The words are not used in the same way everywhere. Schmüdgen calls continuous spectrum the set
of the $\lambda$ for which the range of $\lambda-T$ is not closed, so that it can meet the point
spectrum (Section 2.2 of {cite}`Schmudgen2012`). The approximate point spectrum and its relation
to the boundary of the spectrum are treated by Conway (Section VII.6 of {cite}`Conway1990`) and
Davidson (Sections 4.3 and 4.4 of {cite}`Davidson2025`), who also uses the compression spectrum.
Conway also computes the spectrum, the point spectrum, and the approximate point spectrum of the
right shift on $\ell^p$. The shifts on $\ell^1$ and on its dual are an example of Reed and Simon,
who also treat adjoints and self-adjoint operators (Section VI.3 of {cite}`ReedSimon1980`). For
normal operators the statement is a lemma in the book of Einsiedler and Ward (Lemma 12.11 of
{cite}`EinsiedlerWard2017`). Hille and Phillips give the Volterra operator on $C([0,1])$ and on
the subspace $C_0$ as examples for the residual and for the continuous spectrum, and the
derivative with the condition $u(0)=0$ on $C_0$ as an example for an empty spectrum (Section 5.9
of {cite}`HillePhillips1957`). Schmüdgen computes the spectra of $-i\,d/dx$ with the boundary
conditions of {prf:ref}`ex-parts-spectrum-differentiation` on $L^2$ of an interval (Section 2.3 of
{cite}`Schmudgen2012`).

% formalisation-note

Tau Ceti, by the Tau Ceti contributors, defines the point, the continuous, and the residual spectrum of a partially defined operator in
`TauCeti/Topology/Algebra/Module/LinearPMap/Resolvent/SpectrumParts.lean` and proves the decomposition for closed operators in
`TauCeti/Analysis/Normed/Operator/Resolvent/Spectrum/Parts.lean`. The approximate point spectrum is treated there for bounded operators
only, in `TauCeti/Analysis/Normed/Operator/ApproximatePointSpectrum.lean`, with the inclusion of the boundary of the spectrum. The
theorems on adjoints and on self-adjoint operators are in the file `LinearPMap/SpectrumParts.lean` of the folder `TauCeti/Analysis/InnerProductSpace`, and
the spectrum of a multiplication operator as an essential range is in
`TauCeti/MeasureTheory/Function/Lp/MaximalMultiplication/Spectrum.lean`, with its eigenvalues in `Basic.lean` of the same
folder. Mathlib shows that the spectrum consists of eigenvalues for a space of finite dimension, in
`Mathlib/LinearAlgebra/Eigenspace/Basic.lean`, and it has the spectrum of $a^*$ in an algebra with an involution, in
`Mathlib/Algebra/Algebra/Spectrum/Basic.lean`. The compression spectrum, the mapping theorem for the parts of
the spectrum, and the examples of the Volterra operator and of the differentiation operators on an interval were not found in Mathlib or in
Tau Ceti.
