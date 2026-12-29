(sec-unbounded-spectral-theorem)=
# The spectral theorem for unbounded self-adjoint operators

A self-adjoint operator on a complex Hilbert space, bounded or not, is unitarily equivalent to the multiplication by a real function on a space
$L^2(\mu)$. In another form of the theorem, it is an integral $\int t\,dE(t)$ for a unique spectral measure $E$ on the real line. For example the operator
$-i\,d/dx$ on $L^2(\mathbb{R})$ becomes the multiplication by $\xi$ under the Fourier transform. The spectral measure gives a meaning to $f(A)$ for every Borel
function $f$ and describes the spectrum of $A$.

This page contains the following statements.

* {prf:ref}`thm-self-adjointness-criterion`: when a symmetric operator is self-adjoint.
* {prf:ref}`def-spectral-measure-line`: spectral measures on the real line.
* {prf:ref}`prop-spectral-integrals`: the integral $\int f\,dE$, described by multiplication operators.
* {prf:ref}`thm-spectral-integral-rules`: rules for these integrals.
* {prf:ref}`thm-unbounded-spectral-theorem`: the spectral theorem.
* {prf:ref}`thm-unbounded-functional-calculus`: powers, resolvents, unitary groups, square roots, and commuting operators.
* {prf:ref}`cor-unbounded-multiplication-form`: self-adjoint operators as multiplication operators.
* {prf:ref}`prop-spectral-measure-spectrum`: the spectrum and the spectral measure.
* {prf:ref}`prop-bounded-transform`: the bounded transform $A(I+A^2)^{-1/2}$.
* {prf:ref}`prop-stone-formula`: Stone's formula for the spectral measure.
* {prf:ref}`def-essential-spectrum-self-adjoint`: discrete and essential spectrum.
* {prf:ref}`thm-weyl-criterion`: Weyl's criterion, and compact perturbations.
* {prf:ref}`prop-self-adjoint-compact-resolvent`: operators with compact resolvent.
* {prf:ref}`thm-min-max-unbounded`: the min-max principle.
* {prf:ref}`ex-spectral-measure-multiplication`: multiplication operators and diagonal operators.
* {prf:ref}`ex-momentum-operator-line`: the operators $-i\,d/dx$ and $-d^2/dx^2$ on the line.

Throughout, $H\neq0$ is a complex Hilbert space, and operators on $H$ may be only partially defined ({prf:ref}`def-partially-defined-operator`).
The sum $S+T$ of two such operators has the domain $D(S)\cap D(T)$, and the product $ST$ has the domain $\{x\in D(T):Tx\in D(S)\}$. The resolvent is
$R(\lambda,T)=(\lambda-T)^{-1}$. A *projection* is an orthogonal projection in $B(H)$.

(sec-ust-criterion)=
## A criterion for self-adjointness

:::{prf:theorem} Criterion for self-adjointness
:label: thm-self-adjointness-criterion

Let $T$ be a symmetric operator on $H$, and let $\lambda\in\mathbb{C}\setminus\mathbb{R}$. Then $\|(\lambda-T)x\|\geq|\operatorname{Im}\lambda|\,\|x\|$ for all
$x\in D(T)$, and the following are equivalent:

- (a) $T$ is self-adjoint;
- (b) $T$ is closed and $\ker(\lambda-T^*)=\ker(\overline\lambda-T^*)=0$;
- (c) the operators $\lambda-T$ and $\overline\lambda-T$ map $D(T)$ onto $H$.
:::

:::{prf:proof}
Let $\lambda=\alpha+i\beta$ with real $\alpha,\beta$. Since $\alpha-T$ is symmetric, $\langle(\alpha-T)x,i\beta x\rangle$ is purely imaginary. So
$\|(\lambda-T)x\|^2=\|(\alpha-T)x\|^2+\beta^2\|x\|^2\geq\beta^2\|x\|^2$. A vector $y$ is orthogonal to the range of $\lambda-T$ if and only if
$\langle Tx,y\rangle=\langle x,\overline\lambda y\rangle$ for all $x\in D(T)$. This means that $y\in D(T^*)$ and $T^*y=\overline\lambda y$. So the orthogonal complement of the range of $\lambda-T$ is
$\ker(\overline\lambda-T^*)$, and the same holds for $\overline\lambda$ in the place of $\lambda$.

(a)$\Rightarrow$(b): A self-adjoint operator is closed, and $T^*=T$ has no eigenvector for $\lambda$ or $\overline\lambda$ by the inequality.

(b)$\Rightarrow$(c): By (b) the ranges are dense. They are closed, because $T$ is closed and $\lambda-T$ and $\overline\lambda-T$ are bounded below
({prf:ref}`prop-decomposition-of-the-spectrum`(2)).

(c)$\Rightarrow$(a): Let $y\in D(T^*)$. There is $x\in D(T)$ with $(\lambda-T)x=(\lambda-T^*)y$. Since $T\subseteq T^*$, the vector $y-x$ belongs to
$\ker(\lambda-T^*)$, which is the orthogonal complement of the range of $\overline\lambda-T$. So $y=x\in D(T)$. Hence $T^*=T$.
:::

(sec-ust-measures)=
## Spectral measures

:::{prf:definition} Spectral measure on the line
:label: def-spectral-measure-line

A *spectral measure* on $\mathbb{R}$ with values in $B(H)$ is a map $E$ that assigns to every Borel set $B\subseteq\mathbb{R}$ a projection $E(B)$ on $H$ such
that

1. $E(\mathbb{R})=I$ and $E(B\cap C)=E(B)E(C)$ for all Borel sets $B$ and $C$;
1. $E(B)x=\sum_{n=1}^\infty E(B_n)x$ for all $x\in H$, whenever $B$ is the union of pairwise disjoint Borel sets $B_1,B_2,\dots$

For $x\in H$ let $\mu_x(B)=\langle E(B)x,x\rangle=\|E(B)x\|^2$. This is a finite Borel measure on $\mathbb{R}$ with $\mu_x(\mathbb{R})=\|x\|^2$.
:::

If $I$ is a set and $\mu_i$ is a finite Borel measure on $\mathbb{R}$ for every $i\in I$, we call a set $B\subseteq I\times\mathbb{R}$ measurable if all sets
$B_i=\{t:(i,t)\in B\}$ are Borel sets, and we put $\mu(B)=\sum_{i\in I}\mu_i(B_i)$. We write $\bigsqcup_i\mu_i$ for this measure $\mu$. The space
$L^2(\mu)$ is the Hilbert sum of the spaces $L^2(\mu_i)$. Let $\pi(i,t)=t$. For a measurable function $h$ let $M_h$ be the multiplication operator
$u\mapsto hu$ with its maximal domain, as in {prf:ref}`ex-parts-spectrum-multiplication`. Every measurable set of positive measure $\mu$ contains one of finite
positive measure, namely a set $\{i\}\times B_i$.

:::{prf:proposition} Integrals with respect to a spectral measure
:label: prop-spectral-integrals

Let $E$ be a spectral measure on $\mathbb{R}$ with values in $B(H)$.

1. There are finite Borel measures $\mu_i$ on $\mathbb{R}$, $i\in I$, and a unitary operator $W$ of $H$ onto $L^2(\mu)$ with $\mu=\bigsqcup_i\mu_i$ such that
   $WE(B)W^{-1}=M_{1_B\circ\pi}$ for every Borel set $B\subseteq\mathbb{R}$. If $H$ is separable, we can choose $I$ countable and $\mu$ finite.
1. Let $f\colon\mathbb{R}\to\mathbb{C}$ be a Borel function. The operator
   $$
   \int f\,dE=W^{-1}M_{f\circ\pi}W
   $$
   does not depend on the choice of the measures $\mu_i$ and of $W$ in (1). Its domain is $D_f=\{x\in H:\int|f|^2\,d\mu_x<\infty\}$, and for $x\in D_f$
   $$
   \Bigl\|\Bigl(\int f\,dE\Bigr)x\Bigr\|^2=\int|f|^2\,d\mu_x\qquad\text{and}\qquad\Bigl\langle\Bigl(\int f\,dE\Bigr)x,x\Bigr\rangle=\int f\,d\mu_x.
   $$
   If $f_n$ are Borel functions with $|f_n|\leq|f|$ that converge to $f$ pointwise, then $(\int f_n\,dE)x\to(\int f\,dE)x$ for all $x\in D_f$. If
   $f=\sum_{k=1}^mc_k1_{B_k}$ is a simple function, then $\int f\,dE=\sum_{k=1}^mc_kE(B_k)$.
:::

:::{prf:proof}
(1) For a simple function $f=\sum_kc_k1_{B_k}$ let $T_f=\sum_kc_kE(B_k)$. By the rules for $E$ this does not depend on the representation of $f$, the map
$f\mapsto T_f$ is a homomorphism of algebras, and $T_f^*=T_{\overline f}$. So $\|T_fx\|^2=\langle T_{|f|^2}x,x\rangle=\int|f|^2\,d\mu_x$ for all $x\in H$. The simple functions
are dense in $L^2(\mu_x)$, so there is a linear isometry $V_x\colon L^2(\mu_x)\to H$ with $V_xf=T_fx$ for all simple $f$. Its range $H_x$ is a closed subspace that
contains $x=V_x1$. For a Borel set $B$ and a simple $f$ we have $E(B)V_xf=T_{1_Bf}x=V_x(1_Bf)$. So $E(B)V_x=V_xM_{1_B}$. In particular $H_x$ is invariant
under all $E(B)$. If $y\in H$ is orthogonal to $H_x$, then $\langle E(B)y,z\rangle=\langle y,E(B)z\rangle=0$ for all $z\in H_x$, so $H_y$ is orthogonal to $H_x$.

By Zorn's lemma there is a maximal family $(x_i)_{i\in I}$ of non-zero vectors for which the spaces $H_{x_i}$ are pairwise orthogonal. If their sum were not dense, there would be a
non-zero vector $y$ orthogonal to all of them. Then $H_y$ would be orthogonal to all of them, and the family would not be maximal. So $H$ is the Hilbert sum of the spaces $H_{x_i}$,
and the isometries $V_{x_i}$ give a unitary operator $L^2(\mu)\to H$ with $\mu_i=\mu_{x_i}$. Its inverse $W$ has the required property. If $H$ is separable, then
$I$ is countable. We replace $x_i$ by a multiple with $\sum_i\|x_i\|^2<\infty$. Then $\mu$ is finite.

(2) Let $x\in H$ and $u=Wx$. Then $\mu_x(B)=\|M_{1_B\circ\pi}u\|^2=\int_{\pi^{-1}(B)}|u|^2\,d\mu$ for every Borel set $B$. So
$\int g\,d\mu_x=\int(g\circ\pi)|u|^2\,d\mu$ for every Borel function $g\geq0$, and for every Borel function $g$ that is integrable for $\mu_x$. For $g=|f|^2$ this gives the domain and the first formula. If
$x\in D_f$, then $f$ is integrable for $\mu_x$, because $\mu_x$ is finite, and $g=f$ gives the second formula. If $f_n\to f$ and $|f_n|\leq|f|$, then $(f_n\circ\pi)u\to(f\circ\pi)u$ in $L^2(\mu)$ by dominated convergence. The claim on simple functions
follows from (1). For every Borel function $f$ there are simple functions $f_n$ with $|f_n|\leq|f|$ and $f_n\to f$. So $(\int f\,dE)x$ is the limit of vectors that depend only on $E$ and $x$. Hence $\int f\,dE$ does not depend on
the choices in (1).
:::

:::{prf:theorem} Rules for spectral integrals
:label: thm-spectral-integral-rules

Let $E$ be a spectral measure on $\mathbb{R}$ with values in $B(H)$, let $T_f=\int f\,dE$, and let $f$ and $g$ be Borel functions $\mathbb{R}\to\mathbb{C}$.

1. The operator $T_f$ is closed and densely defined, and $T_f^*=T_{\overline f}$. In particular $T_f$ is self-adjoint if $f$ is real.
1. If $f$ is bounded, then $T_f\in B(H)$ and $\|T_f\|\leq\sup|f|$. The map $f\mapsto T_f$ is a homomorphism from the algebra of the bounded Borel functions into $B(H)$. If the
   functions $f_n$ are uniformly bounded and converge to $f$ pointwise, then $T_{f_n}x\to T_fx$ for all $x\in H$.
1. We have $T_f+T_g\subseteq T_{f+g}$ and $T_fT_g\subseteq T_{fg}$, and the domain of $T_fT_g$ is $D(T_g)\cap D(T_{fg})$. If $g$ is bounded, then
   $T_f+T_g=T_{f+g}$ and $T_fT_g=T_{fg}$.
1. A number $\lambda\in\mathbb{C}$ belongs to $\sigma(T_f)$ if and only if $E(\{t:|f(t)-\lambda|<\varepsilon\})\neq0$ for every $\varepsilon>0$. The kernel of $\lambda-T_f$ is the range of
   $E(\{t:f(t)=\lambda\})$.
:::

:::{prf:proof}
By {prf:ref}`prop-spectral-integrals` we may suppose that $H=L^2(\mu)$ and $T_f=M_h$ with $h=f\circ\pi$. Let also $k=g\circ\pi$.

(1) The operator $M_h$ is closed by {prf:ref}`ex-parts-spectrum-multiplication`. Let $A_n=\{|h|\leq n\}$. For every $u\in L^2(\mu)$ the functions $1_{A_n}u$ belong to $D(M_h)$ and converge to $u$. So $M_h$ is
densely defined. Clearly $M_{\overline h}\subseteq M_h^*$. Let $v\in D(M_h^*)$ and $w=M_h^*v$. Then $\int hu\overline v\,d\mu=\int u\overline w\,d\mu$ for all $u\in D(M_h)$. For
$u=1_{A_n}(\overline hv-w)$, which belongs to $D(M_h)$, we get $\int_{A_n}|\overline hv-w|^2\,d\mu=0$. So $\overline hv=w\in L^2(\mu)$, and $v\in D(M_{\overline h})$.

(2) This is clear for multiplication operators. The last claim follows by dominated convergence, because $|h_nu|\leq C|u|$ for a constant $C$.

(3) The first inclusion is clear. A function $u$ lies in the domain of $M_hM_k$ if and only if $u$, $ku$, and $hku$ belong to $L^2(\mu)$. This proves the claims on the product. If $k$ is bounded, then
$D(M_k)=L^2(\mu)$, and $(h+k)u\in L^2(\mu)$ if and only if $hu\in L^2(\mu)$.

(4) By {prf:ref}`ex-parts-spectrum-multiplication` the spectrum of $M_h$ is the essential range of $h$. The set $\{|h-\lambda|<\varepsilon\}$ is $\pi^{-1}(B)$ for $B=\{|f-\lambda|<\varepsilon\}$. It has positive measure if and only if
$M_{1_B\circ\pi}\neq0$, that is, $E(B)\neq0$. A function $u$ satisfies $(\lambda-h)u=0$ if and only if it vanishes almost everywhere outside $\{h=\lambda\}$.
:::

(sec-ust-theorem)=
## The spectral theorem

:::{prf:theorem} Spectral theorem
:label: thm-unbounded-spectral-theorem

For every self-adjoint operator $A$ on $H$ there is exactly one spectral measure $E_A$ on $\mathbb{R}$ with values in $B(H)$ such that

$$
A=\int t\,dE_A(t).
$$

Conversely, for every spectral measure $E$ on $\mathbb{R}$ the operator $\int t\,dE(t)$ is self-adjoint. For a Borel function $f\colon\mathbb{R}\to\mathbb{C}$ we write $f(A)=\int f\,dE_A$.
:::

:::{prf:proof}
The converse is {prf:ref}`thm-spectral-integral-rules`(1).

*Existence.* By {prf:ref}`prop-spectrum-normal-operators`(2) we have $\sigma(A)\subseteq\mathbb{R}$. Let $N=R(i,A)$. It is injective, and its range is $D(A)$. By
{prf:ref}`prop-spectrum-of-the-adjoint`(2) its adjoint is $R(-i,A)$, and the two resolvents commute ({prf:ref}`prop-partially-defined-resolvent`(3)). So $N$ is normal. Let $F$ be
the spectral resolution of $N$, a projection-valued measure over $\sigma(N)$ with $N=\int z\,dF$ ({prf:ref}`thm-spectral-theorem`). It satisfies $F(B\cap C)=F(B)F(C)$, because $F$ is additive and $F(B)F(C)=0$ for disjoint $B$ and $C$, and
$F(B)x=\sum_nF(B_n)x$ if $B$ is the union of the pairwise disjoint sets $B_n$, because $F(B)$ is the supremum of the projections $F(B_n)$, which are pairwise orthogonal. Let $r(t)=1/(i-t)$ for $t\in\mathbb{R}$. This function is injective, and $t=i-1/r(t)$.
For $\nu\neq0$ we have

$$
\nu-N=\nu\Bigl(i-\frac1\nu-A\Bigr)N .
$$

If $\nu\notin r(\mathbb{R})$, then $i-1/\nu$ is not real, so $i-1/\nu-A$ maps $D(A)$ bijectively onto $H$, and $\nu-N$ is bijective. Hence $\sigma(N)\subseteq r(\mathbb{R})\cup\{0\}$. Let $P=F(\sigma(N)\cap\{0\})$. Then
$NP=\int z1_{\{0\}}\,dF=0$. Since $N$ is injective, $P=0$. For a Borel set $B\subseteq\mathbb{R}$ let

$$
E(B)=F(r(B)\cap\sigma(N)).
$$

The set $r(B)$ is a Borel set, because $r$ is a homeomorphism of $\mathbb{R}$ onto the circle $r(\mathbb{R})\cup\{0\}$ without the point $0$. So $E$ is a spectral measure, and $E(\mathbb{R})=F(\sigma(N)\setminus\{0\})=I$. For a bounded Borel function $g$ on $\mathbb{C}$ we have
$\int g\circ r\,dE=\int_{\sigma(N)}g\,dF$. This is clear if $g$ is the indicator function of a Borel set, so it holds for simple functions, and then for all bounded $g$, because these are uniform limits of simple functions. With $g(z)=z$ on $\sigma(N)$ we get
$\int(i-t)^{-1}\,dE(t)=N$. Let $A'=\int t\,dE(t)$. By {prf:ref}`thm-spectral-integral-rules`(3) we have $(i-A')N=I$ and $N(i-A')\subseteq I$. So $N=R(i,A')$, and hence $D(A')=NH=D(A)$ and
$i-A'=N^{-1}=i-A$.

*Uniqueness.* Let $E$ be a spectral measure with $A=\int t\,dE(t)$. For $\lambda\in\mathbb{C}\setminus\mathbb{R}$ let $r_\lambda(t)=1/(\lambda-t)$. As above we get $\int r_\lambda\,dE=R(\lambda,A)$. So the integrals
$\int g\,d\mu_x=\langle(\int g\,dE)x,x\rangle$ are determined by $A$ for all $g$ in the linear span $L$ of the functions $r_\lambda$, and then for all $g$ in the closure $\overline L$ of $L$ in $C_0(\mathbb{R})$. For $\lambda\neq\kappa$ we have
$r_\lambda r_\kappa=(r_\lambda-r_\kappa)/(\kappa-\lambda)$, and $r_\lambda^2$ is the uniform limit of $r_\lambda r_\kappa$ for $\kappa\to\lambda$. So $\overline L$ is a subalgebra. It is closed under complex conjugation, it separates the points of $\mathbb{R}$, and it vanishes nowhere. So
$\overline L=C_0(\mathbb{R})$ ({prf:ref}`cor-stone-weierstrass-vanishing`). A bounded continuous function $g$ is the pointwise limit of the functions $\max(0,1-|t|/n)\,g(t)$, so $\int g\,d\mu_x$ is determined by $A$ for these $g$
too. By {prf:ref}`thm-measures-determined-by-continuous-functions` the measure $\mu_x$ is determined by $A$. This holds for all $x\in H$, so the numbers $\langle E(B)x,x\rangle$ and hence the operators $E(B)$ are determined by $A$
({prf:ref}`prop-polarization`).
:::

:::{prf:theorem} Functional calculus
:label: thm-unbounded-functional-calculus

Let $A$ be a self-adjoint operator on $H$.

1. We have $f(A)=R(\lambda,A)$ for $\lambda\in\mathbb{C}\setminus\mathbb{R}$ and $f(t)=1/(\lambda-t)$. For $n\geq1$ and $f(t)=t^n$ we have $f(A)=A^n$. For $s\in\mathbb{R}$ and
   $f(t)=e^{ist}$ the operator $f(A)$ is the unitary operator $e^{isA}$ of Stone's theorem.
1. If $A\in B(H)$, then $E_A(B)=E_{B\cap\sigma(A)}(A)$ for the spectral resolution of $A$ in {prf:ref}`thm-spectral-theorem`, and $f(A)$ for a bounded Borel function $f$ is the operator of
   {prf:ref}`thm-borel-functional-calculus`.
1. Let $S\in B(H)$. We have $SA\subseteq AS$ if and only if $S$ commutes with $E_A(B)$ for every Borel set $B$. In this case $Sf(A)\subseteq f(A)S$ for every Borel function $f$.
1. If $\langle Ax,x\rangle\geq0$ for all $x\in D(A)$, then there is exactly one self-adjoint operator $C$ on $H$ with $\langle Cx,x\rangle\geq0$ for all $x\in D(C)$ and $C^2=A$, namely
   $C=f(A)$ for $f(t)=\sqrt{\max(t,0)}$.
:::

:::{prf:proof}
We write $E=E_A$.

(1) The first claim was shown in the previous proof. Let the second one hold for $n$. By {prf:ref}`thm-spectral-integral-rules`(3) the operator $A^{n+1}=AA^n$ is the restriction of $\int t^{n+1}\,dE(t)$ to those vectors $x$ in its domain for which
$\int t^{2n}\,d\mu_x<\infty$. This holds for all $x$ in the domain, because $t^{2n}\leq1+t^{2n+2}$. For the third claim let $U(s)=\int e^{ist}\,dE(t)$. By {prf:ref}`thm-spectral-integral-rules`(2) these operators form a strongly continuous unitary group. For $x\in D(A)$ we have

$$
\Bigl\|\frac{U(s)x-x}s-iAx\Bigr\|^2=\int\Bigl|\frac{e^{ist}-1}s-it\Bigr|^2\,d\mu_x(t)\longrightarrow0\qquad(s\to0)
$$

by dominated convergence, because the integrand is at most $4t^2$. By {prf:ref}`thm-stone` the generator of $U$ is $iG$ with a self-adjoint operator $G$, and we have shown that $A\subseteq G$. So $G=G^*\subseteq A^*=A$, and $G=A$.

(2) The projections $E_{B\cap\sigma(A)}(A)$ form a spectral measure on $\mathbb{R}$ with $\int t\,dE=A$. So the claim on $E_A$ follows from the uniqueness. The claim on $f(A)$ holds for simple functions, and both sides are continuous for uniform convergence.

(3) Let $SA\subseteq AS$. For $\lambda\in\mathbb{C}\setminus\mathbb{R}$ we have $S(\lambda-A)\subseteq(\lambda-A)S$, and so $R(\lambda,A)S=SR(\lambda,A)$. By the density that was shown in the previous proof, $S$ commutes with $g(A)$ for all $g\in C_0(\mathbb{R})$. If $B$ is open, then $1_B$ is the
pointwise limit of functions in $C_0(\mathbb{R})$ with values in $[0,1]$. So $S$ commutes with $E(B)$ by {prf:ref}`thm-spectral-integral-rules`(2). The Borel sets $B$ for which $S$ commutes with $E(B)$ form a system that is closed under complements and
under countable unions of pairwise disjoint sets. It contains the open sets, and the intersection of two open sets is open. So it contains all Borel sets ({prf:ref}`thm-pi-lambda`).

Now let $S$ commute with all $E(B)$, and let $x\in D(f(A))$. Then $\mu_{Sx}(B)=\|SE(B)x\|^2\leq\|S\|^2\mu_x(B)$ for every $B$. So $Sx\in D(f(A))$. Let $f_n$ be simple functions with $|f_n|\leq|f|$ and $f_n\to f$. Then
$Sf(A)x=\lim_nSf_n(A)x=\lim_nf_n(A)Sx=f(A)Sx$. For $f(t)=t$ this is $SA\subseteq AS$.

(4) Let $B_n=[-n,-1/n]$ and $x=E(B_n)y$ for some $y\in H$. Then $x\in D(A)$ and $0\leq\langle Ax,x\rangle=\int_{B_n}t\,d\mu_x(t)\leq-\frac1n\|x\|^2$. So $E(B_n)=0$ for all $n$, and hence $E((-\infty,0))=0$. The operator $C=f(A)$ is self-adjoint, $\langle Cx,x\rangle=\int f\,d\mu_x\geq0$ for $x\in D(C)$, and
$C^2=\int f(t)^2\,dE(t)=\int t\,dE(t)=A$. For the domains note that $f^2\leq1+f^4$. Let $C'$ be another operator with these properties, and let $E'$ be its spectral measure. As we have seen, $E'((-\infty,0))=0$. Let $E''(B)=E'(\{s\geq0:s^2\in B\})$. This is a spectral
measure, and $\int t\,dE''(t)=\int s^2\,dE'(s)=C'^2=A$. So $E''=E$ by the uniqueness in {prf:ref}`thm-unbounded-spectral-theorem`. This determines $E'$, and $C'=C$.
:::

:::{prf:corollary} Multiplication operators
:label: cor-unbounded-multiplication-form

For every self-adjoint operator $A$ on $H$ there are a measure space $(\Omega,\mu)$, a measurable function $h\colon\Omega\to\mathbb{R}$, and a unitary operator $W$ of $H$ onto $L^2(\mu)$ with $WAW^{-1}=M_h$, that is,
$WD(A)=\{u\in L^2(\mu):hu\in L^2(\mu)\}$ and $WAx=h\,Wx$ for all $x\in D(A)$. Moreover $Wf(A)W^{-1}=M_{f\circ h}$ for every Borel function $f\colon\mathbb{R}\to\mathbb{C}$. If $H$ is separable, we can choose $\mu$ finite.
:::

:::{prf:proof}
We apply {prf:ref}`prop-spectral-integrals` to $E_A$ and take $\Omega=I\times\mathbb{R}$ and $h=\pi$.
:::

(sec-ust-spectrum)=
## The spectrum

:::{prf:proposition} Spectrum and spectral measure
:label: prop-spectral-measure-spectrum

Let $A$ be a self-adjoint operator on $H$, and let $E=E_A$.

1. A number $\lambda\in\mathbb{R}$ belongs to $\sigma(A)$ if and only if $E((\lambda-\varepsilon,\lambda+\varepsilon))\neq0$ for every $\varepsilon>0$. We have $E(\mathbb{R}\setminus\sigma(A))=0$ and
   $\sigma(A)\neq\emptyset$. The operator $A$ belongs to $B(H)$ if and only if $\sigma(A)$ is bounded.
1. For $\lambda\in\mathbb{R}$ the projection $E(\{\lambda\})$ has the range $\ker(\lambda-A)$. Every isolated point of $\sigma(A)$ is an eigenvalue of $A$.
1. If $\lambda\in\rho(A)$, then $\|R(\lambda,A)\|=1/\operatorname{dist}(\lambda,\sigma(A))$.
1. If $f\colon\mathbb{R}\to\mathbb{C}$ is continuous, then $\sigma(f(A))$ is the closure of $f(\sigma(A))$.
1. We have $\inf\sigma(A)=\inf\{\langle Ax,x\rangle:x\in D(A),\|x\|=1\}$, where both sides can be $-\infty$.
:::

:::{prf:proof}
(1) The first claim is {prf:ref}`thm-spectral-integral-rules`(4) for $f(t)=t$. The open set $\mathbb{R}\setminus\sigma(A)$ is a countable union of intervals $J$ with $E(J)=0$. So $E(\mathbb{R}\setminus\sigma(A))=0$. Since $E(\mathbb{R})=I\neq0$, the spectrum is not empty. If it is bounded, then $A=\int t1_{\sigma(A)}(t)\,dE(t)$
is bounded. The spectrum of an operator in $B(H)$ is bounded.

(2) The first claim is {prf:ref}`thm-spectral-integral-rules`(4). If $\lambda$ is an isolated point of $\sigma(A)$, then $E(\{\lambda\})=E((\lambda-\varepsilon,\lambda+\varepsilon))\neq0$ for small $\varepsilon$ by (1).

(3) Let $\delta=\operatorname{dist}(\lambda,\sigma(A))$, and let $g(t)=1/(\lambda-t)$ for $t\in\sigma(A)$ and $g(t)=0$ for the other $t$. By {prf:ref}`thm-spectral-integral-rules`(3), $R(\lambda,A)=g(A)$, so its norm is at most $1/\delta$. For $\varepsilon>0$ there is $s\in\sigma(A)$ with
$|\lambda-s|\leq\delta+\varepsilon$, and by (1) there is a unit vector $x$ in the range of $E((s-\varepsilon,s+\varepsilon))$. Then $\mu_x$ is concentrated on this interval, and
$\|R(\lambda,A)x\|^2=\int|g|^2\,d\mu_x\geq(\delta+2\varepsilon)^{-2}$.

(4) By (1) an open set $G$ satisfies $E(G)\neq0$ if and only if $G$ meets $\sigma(A)$. So by {prf:ref}`thm-spectral-integral-rules`(4), $\lambda\in\sigma(f(A))$ if and only if for every $\varepsilon>0$ there is $t\in\sigma(A)$ with $|f(t)-\lambda|<\varepsilon$.

(5) For a unit vector $x\in D(A)$ we have $\langle Ax,x\rangle=\int_{\sigma(A)}t\,d\mu_x(t)\geq\inf\sigma(A)$. For $s\in\sigma(A)$ and $\varepsilon>0$ there is a unit vector $x$ in the range of $E((s-\varepsilon,s+\varepsilon))$. It belongs to $D(A)$, and
$\langle Ax,x\rangle\leq s+\varepsilon$.
:::

:::{prf:proposition} Bounded transform
:label: prop-bounded-transform

For a self-adjoint operator $A$ on $H$ let

$$
Z_A=A(I+A^2)^{-1/2},
$$

where $(I+A^2)^{-1/2}$ is the positive square root of the operator $(I+A^2)^{-1}\in B(H)$. Let $b(t)=t/\sqrt{1+t^2}$ for $t\in\mathbb{R}$.

1. We have $Z_A=b(A)$. The operator $Z_A$ belongs to $B(H)$ and is self-adjoint, $\|Z_A\|\leq1$, and $I-Z_A^2=(I+A^2)^{-1}$.
1. For every Borel set $B\subseteq\mathbb{R}$ we have $E_A(B)=E_{Z_A}(b(B))$.
1. The map $A\mapsto Z_A$ is a bijection from the set of all self-adjoint operators on $H$ onto the set of all self-adjoint operators $Z\in B(H)$ with $\|Z\|\leq1$ and $\ker(I-Z^2)=0$. Its inverse is $Z\mapsto Z(I-Z^2)^{-1/2}$, where $(I-Z^2)^{-1/2}$ is the inverse of the injective operator $(I-Z^2)^{1/2}$.
1. The operator $A$ belongs to $B(H)$ if and only if $\|Z_A\|<1$.
:::

:::{prf:proof}
(1) Let $r(t)=1/(1+t^2)$. By {prf:ref}`thm-unbounded-functional-calculus`(1) and {prf:ref}`thm-spectral-integral-rules`(3) the operator $I+A^2$ is $\int(1+t^2)\,dE_A(t)$, and
$(I+A^2)\,r(A)=I$ and $r(A)(I+A^2)\subseteq I$. So $r(A)\in B(H)$ is the inverse of $I+A^2$. The operator $\sqrt r(A)$ is positive, and its square is $r(A)$. Hence it is $(I+A^2)^{-1/2}$. Since $\sqrt r$ is bounded, $A\sqrt r(A)=b(A)$ by {prf:ref}`thm-spectral-integral-rules`(3). The function $b$ is real, $|b|<1$, and $1-b^2=r$. The other claims follow from
{prf:ref}`thm-spectral-integral-rules`(1) and (2).

(2) The function $b$ is a homeomorphism of $\mathbb{R}$ onto the interval $(-1,1)$. Let $E'(B)=E_A(b^{-1}(B))$. This is a spectral measure on $\mathbb{R}$, and $\int s\,dE'(s)=\int b\,dE_A=Z_A$. So $E'=E_{Z_A}$ by the uniqueness in {prf:ref}`thm-unbounded-spectral-theorem`. If $B$ is a Borel set, then $b(B)$ is a Borel set too, and $E_{Z_A}(b(B))=E_A(B)$.

(3) By (1) the kernel of $I-Z_A^2$ is $0$. By (2) the operator $Z_A$ determines $E_A$, and hence $A$. Now let $Z\in B(H)$ be self-adjoint with $\|Z\|\leq1$ and $\ker(I-Z^2)=0$, and let $F=E_Z$. Since $\sigma(Z)\subseteq[-1,1]$, we have $F(\mathbb{R}\setminus[-1,1])=0$ by {prf:ref}`prop-spectral-measure-spectrum`(1). By {prf:ref}`thm-spectral-integral-rules`(4) for $f(s)=s^2$, the
range of $F(\{-1,1\})$ is $\ker(I-Z^2)=0$. So $F((-1,1))=I$, and $E(B)=F(b(B))$ is a spectral measure on $\mathbb{R}$. Let $A=\int t\,dE(t)$. Then $E_A=E$ and

$$
Z_A=\int b\,dE=\int_{(-1,1)}s\,dF(s)=Z .
$$

For $|s|<1$ let $k(s)=\sqrt{1-s^2}$, $h(s)=1/k(s)$, and $c(s)=s\,h(s)$, and let these functions be $0$ for the other $s$. The inverse of $b$ is the restriction of $c$ to $(-1,1)$, so $A=\int c\,dF=c(Z)$. The operator $k(Z)$ is the positive square root of $I-Z^2$. We have $k(Z)h(Z)\subseteq I$ and $h(Z)k(Z)=I$, so $h(Z)$ is the inverse of $k(Z)$. By {prf:ref}`thm-spectral-integral-rules`(3) the operator
$Zh(Z)$ is the restriction of $c(Z)$ to $D(h(Z))\cap D(c(Z))$. Since $h^2=1+c^2$ on $(-1,1)$, we have $D(c(Z))\subseteq D(h(Z))$. Hence $A=c(Z)=Zh(Z)$.

(4) Let $A\in B(H)$. Then $\sigma(A)\subseteq[-n,n]$ for some $n$, and $E_A(\mathbb{R}\setminus[-n,n])=0$. So $\|Z_A\|\leq b(n)<1$. Conversely, let $\rho=\|Z_A\|<1$. Then $E_{Z_A}(\mathbb{R}\setminus[-\rho,\rho])=0$. The function $c$ is bounded on $[-\rho,\rho]$, and so $A=c(Z_A)\in B(H)$.
:::

The bounded transform reduces questions on unbounded self-adjoint operators to bounded ones. For example, the spectral theorem for $A$ can be derived from the spectral theorem for the bounded operator $Z_A$.

:::{prf:proposition} Stone's formula
:label: prop-stone-formula

Let $A$ be a self-adjoint operator on $H$, and let $a<b$ be real numbers. For every $x\in H$

$$
\frac12\bigl(E_A([a,b])+E_A((a,b))\bigr)x=\lim_{\varepsilon\downarrow0}\frac1{2\pi i}\int_a^b\bigl(R(s-i\varepsilon,A)-R(s+i\varepsilon,A)\bigr)x\,ds.
$$
:::

:::{prf:proof}
For $\varepsilon>0$ let

$$
\begin{aligned}
f_\varepsilon(t)&=\frac1{2\pi i}\int_a^b\Bigl(\frac1{s-i\varepsilon-t}-\frac1{s+i\varepsilon-t}\Bigr)ds=\frac1\pi\int_a^b\frac{\varepsilon\,ds}{(s-t)^2+\varepsilon^2}\\
&=\frac1\pi\Bigl(\arctan\frac{b-t}\varepsilon-\arctan\frac{a-t}\varepsilon\Bigr).
\end{aligned}
$$

The integrand is a function of $s\in[a,b]$ that is Lipschitz uniformly in $t\in\mathbb{R}$. So the Riemann sums converge uniformly in $t$, and $f_\varepsilon(A)$ is the integral of the operators $\frac1{2\pi i}(R(s-i\varepsilon,A)-R(s+i\varepsilon,A))$. We have $0\leq f_\varepsilon\leq1$. For $\varepsilon\downarrow0$ the functions converge to $1$ on $(a,b)$, to $\frac12$ at $a$ and $b$, and to $0$ elsewhere. The claim follows from {prf:ref}`thm-spectral-integral-rules`(2).
:::

:::{prf:definition} Discrete and essential spectrum
:label: def-essential-spectrum-self-adjoint

Let $A$ be a self-adjoint operator on $H$. The *discrete spectrum* $\sigma_d(A)$ is the set of the isolated points $\lambda$ of $\sigma(A)$ for which the eigenspace $\ker(\lambda-A)$ has finite dimension. The *essential spectrum* of $A$ is
$\sigma_{ess}(A)=\sigma(A)\setminus\sigma_d(A)$.
:::

:::{prf:theorem} Weyl's criterion
:label: thm-weyl-criterion

Let $A$ be a self-adjoint operator on $H$.

1. A number $\lambda\in\mathbb{C}$ belongs to $\sigma(A)$ if and only if there are unit vectors $x_n\in D(A)$ with $(\lambda-A)x_n\to0$.
1. For $\lambda\in\mathbb{R}$ the following are equivalent:
   - (a) $\lambda\in\sigma_{ess}(A)$;
   - (b) for every $\varepsilon>0$ the range of $E_A((\lambda-\varepsilon,\lambda+\varepsilon))$ has infinite dimension;
   - (c) there is an orthonormal sequence of vectors $x_n\in D(A)$ with $(\lambda-A)x_n\to0$;
   - (d) there are unit vectors $x_n\in D(A)$ with $x_n\to0$ weakly and $(\lambda-A)x_n\to0$.

   In particular $\sigma_{ess}(A)$ is closed.
1. If $K\in B(H)$ is compact and self-adjoint, then $A+K$ is self-adjoint with the domain $D(A)$, and $\sigma_{ess}(A+K)=\sigma_{ess}(A)$.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-spectrum-normal-operators`(2).

(2) We write $E=E_A$ and $J_\varepsilon=(\lambda-\varepsilon,\lambda+\varepsilon)$.

(a)$\Rightarrow$(b): Suppose that the range $Y$ of $E(J_\varepsilon)$ has finite dimension. For pairwise disjoint sets $B_1,\dots,B_k\subseteq J_\varepsilon$ with $E(B_j)\neq0$ the ranges of $E(B_j)$ are pairwise orthogonal subspaces of $Y$, so $k\leq\dim Y$. By
{prf:ref}`prop-spectral-measure-spectrum`(1) it follows that $\sigma(A)\cap J_\varepsilon$ is finite. So $\lambda$ is not in $\sigma(A)$, or it is an isolated point of $\sigma(A)$ and $\ker(\lambda-A)\subseteq Y$ has finite dimension.

(b)$\Rightarrow$(c): We choose $x_n$ inductively as a unit vector in the range of $E(J_{1/n})$ that is orthogonal to $x_1,\dots,x_{n-1}$. Then $\|(\lambda-A)x_n\|\leq1/n$.

(c)$\Rightarrow$(d): An orthonormal sequence converges weakly to $0$ by Bessel's inequality.

(d)$\Rightarrow$(a): By (1), $\lambda\in\sigma(A)$. Suppose that $\lambda\in\sigma_d(A)$. Then $P=E(\{\lambda\})$ has finite rank, so $Px_n\to0$ in norm. There is $\varepsilon>0$ with $E(J_\varepsilon)=P$. For $y_n=x_n-Px_n$ the measure $\mu_{y_n}$ vanishes on $J_\varepsilon$, so
$\|(\lambda-A)x_n\|=\|(\lambda-A)y_n\|\geq\varepsilon\|y_n\|\to\varepsilon$. This is a contradiction.

If (b) fails for $\lambda$ and $\varepsilon$, then it fails for all points of $J_\varepsilon$. So $\sigma_{ess}(A)$ is closed.

(3) Let $y\in H$. The functional $x\mapsto\langle(A+K)x,y\rangle$ on $D(A)$ is bounded if and only if $x\mapsto\langle Ax,y\rangle$ is. So $D((A+K)^*)=D(A^*)=D(A)$ and $(A+K)^*=A+K$. If $x_n\to0$ weakly, then $Kx_n\to0$ weakly, and every subsequence of $(Kx_n)$ has a subsequence that converges in norm, because $(x_n)$ is bounded. The limit is $0$, and so $Kx_n\to0$ in norm. So
condition (d) holds for $A$ if and only if it holds for $A+K$.
:::

:::{prf:proposition} Operators with compact resolvent
:label: prop-self-adjoint-compact-resolvent

Let $A$ be a self-adjoint operator on $H$. The following are equivalent:

- (a) $R(\lambda,A)$ is compact for some $\lambda\in\rho(A)$;
- (b) $R(\lambda,A)$ is compact for every $\lambda\in\rho(A)$;
- (c) $\sigma_{ess}(A)=\emptyset$;
- (d) $H$ has an orthonormal basis $(e_j)_{j\in I}$ with $Ae_j=\lambda_je_j$ and real numbers $\lambda_j$ such that $\{j:|\lambda_j|\leq r\}$ is finite for every $r>0$.
:::

:::{prf:proof}
(a)$\Rightarrow$(b): By {prf:ref}`prop-partially-defined-resolvent`(3), $R(\kappa,A)=R(\lambda,A)+(\lambda-\kappa)R(\lambda,A)R(\kappa,A)$, and this is compact.

(b)$\Rightarrow$(c): Let $\lambda\in\sigma_{ess}(A)$, and let $(x_n)$ be as in {prf:ref}`thm-weyl-criterion`(2)(d). Then $(i-A)x_n=(i-\lambda)x_n+z_n$ with $z_n\to0$. We apply $R(i,A)$ and get $x_n=(i-\lambda)R(i,A)x_n+R(i,A)z_n\to0$, because $R(i,A)$ is compact. This contradicts $\|x_n\|=1$.

(c)$\Rightarrow$(d): The spectrum consists of isolated points, and it is closed. So $\sigma(A)\cap[-r,r]$ is finite for every $r>0$, and $\sigma(A)$ is countable. Since $E_A(\mathbb{R}\setminus\sigma(A))=0$, the space $H$ is the Hilbert sum of the eigenspaces $E_A(\{\lambda\})H$ with $\lambda\in\sigma(A)$, and
they have finite dimension. Orthonormal bases of these spaces form together the required basis.

(d)$\Rightarrow$(a): We have $R(i,A)e_j=(i-\lambda_j)^{-1}e_j$ for all $j\in I$. For $r>0$ let $K_r$ be the operator of finite rank that agrees with $R(i,A)$ on the vectors $e_j$ with $|\lambda_j|\leq r$ and maps the others to $0$. Then $\|R(i,A)-K_r\|\leq1/r$. So $R(i,A)$ is compact.
:::

A self-adjoint operator $A$ is *bounded below* if there is $\gamma\in\mathbb{R}$ with $\langle Ax,x\rangle\geq\gamma\|x\|^2$ for all $x\in D(A)$. By {prf:ref}`prop-spectral-measure-spectrum`(5) this means that $\sigma(A)\subseteq[\gamma,\infty)$ for some $\gamma$.

:::{prf:theorem} Min-max principle
:label: thm-min-max-unbounded

Let $A$ be a self-adjoint operator on $H$ that is bounded below. For $1\leq n\leq\dim H$, $n$ finite, let

$$
m_n(A)=\inf_V\max\{\langle Ax,x\rangle:x\in V,\ \|x\|=1\},
$$

where $V$ runs through the subspaces of $D(A)$ of dimension $n$. Let $\beta=\inf\sigma_{ess}(A)$, with $\beta=\infty$ if $\sigma_{ess}(A)=\emptyset$.

1. We have $m_n(A)=\inf\{c\in\mathbb{R}:\dim E_A((-\infty,c))H\geq n\}$.
1. The points of $\sigma(A)$ below $\beta$ are eigenvalues of finite multiplicity that can accumulate only at $\beta$. Let $\lambda_1\leq\lambda_2\leq\cdots$ be these eigenvalues, repeated according to their multiplicities, and let $N\in\{0,1,2,\dots,\infty\}$ be their number. Then $m_n(A)=\lambda_n$ for
   $n\leq N$ and $m_n(A)=\beta$ for $n>N$.
1. Let $B$ be a self-adjoint operator on $H$ with $D(B)\subseteq D(A)$ and $\langle Ax,x\rangle\leq\langle Bx,x\rangle$ for all $x\in D(B)$. Then $B$ is bounded below, and $m_n(A)\leq m_n(B)$ for all $n$.
:::

:::{prf:proof}
We write $E=E_A$ and $H_c=E((-\infty,c))H$ for $c\in\mathbb{R}$. Since $E((-\infty,\gamma))=0$ for some $\gamma\in\mathbb{R}$, we have $H_c\subseteq D(A)$, and $\langle Ax,x\rangle=\int_{(-\infty,c)}t\,d\mu_x(t)\leq c\|x\|^2$ for $x\in H_c$.

(1) If $\dim H_c\geq n$, we choose $V\subseteq H_c$ and get $m_n(A)\leq c$. If $\dim H_c<n$, then every subspace $V\subseteq D(A)$ of dimension $n$ contains a unit vector $x$ orthogonal to $H_c$. Then $\mu_x((-\infty,c))=0$ and $\langle Ax,x\rangle\geq c$. So $m_n(A)\geq c$. The dimension of $H_c$ increases with $c$, and it is at least $n$ for large $c$, because the
union of the spaces $H_c$ is dense in $H$. This proves (1).

(2) The points of $\sigma(A)$ below $\beta$ belong to $\sigma_d(A)$, and they do not accumulate at a point below $\beta$, because such a point would lie in $\sigma_{ess}(A)$. So for $c<\beta$ the set $\sigma(A)\cap(-\infty,c)$ is finite, and $H_c$ is the sum of the eigenspaces for its points. Hence $\dim H_c$ is the number
of the indices $j$ with $\lambda_j<c$. For $n\leq N$ this number is at least $n$ if $\lambda_n<c<\beta$, and it is less than $n$ if $c\leq\lambda_n$. So $m_n(A)=\lambda_n$ by (1). Let $n>N$. If $\beta=\infty$, then $\dim H=N$ by {prf:ref}`prop-self-adjoint-compact-resolvent`, which contradicts $n\leq\dim H$. So $\beta<\infty$. For $c<\beta$ we have
$\dim H_c\leq N<n$, and for $c>\beta$ the space $H_c$ has infinite dimension by {prf:ref}`thm-weyl-criterion`(2). So $m_n(A)=\beta$.

(3) The first claim is clear. For a subspace $V\subseteq D(B)$ the maximum for $A$ is at most the maximum for $B$, and $V\subseteq D(A)$.
:::

(sec-ust-examples)=
## Examples

:::{prf:example} Multiplication operators and diagonal operators
:label: ex-spectral-measure-multiplication

Let $(\Omega,\mu)$ be a measure space as in {prf:ref}`ex-parts-spectrum-multiplication`, and let $h\colon\Omega\to\mathbb{R}$ be measurable. The projections $E(B)u=1_{h^{-1}(B)}u$ form a spectral measure on $\mathbb{R}$ with values in $B(L^2(\mu))$. We have
$\int f\,dE=M_{f\circ h}$ for every Borel function $f$. For simple functions this is clear, and in general both sides have the domain $\{u:\int|f\circ h|^2|u|^2\,d\mu<\infty\}$, and $(f_n\circ h)u\to(f\circ h)u$ for simple functions $f_n$ with $|f_n|\leq|f|$ and $f_n\to f$. With $f(t)=t$ we see that $M_h$ is self-adjoint and that $E$ is its spectral measure.

If $\mu$ is the counting measure on $\mathbb{N}$ and $h(n)=a_n$, we get the diagonal operator $(x_n)\mapsto(a_nx_n)$ on $\ell^2$. Its spectrum is the closure of $\{a_n:n\in\mathbb{N}\}$, and $E(B)$ is the projection onto the closed span of the unit vectors $e_n$ with $a_n\in B$. A number $\lambda$ belongs to the essential
spectrum if and only if $\{n:|a_n-\lambda|<\varepsilon\}$ is infinite for every $\varepsilon>0$.
:::

:::{prf:example} Momentum and kinetic energy on the line
:label: ex-momentum-operator-line

On $L^2(\mathbb{R})$ let $Pu=-iu'$ with the domain $W^{1,2}(\mathbb{R})$ of the functions whose weak derivative belongs to $L^2(\mathbb{R})$. By {prf:ref}`ex-translation-group` this operator is self-adjoint, and $e^{isP}$ is the translation $u\mapsto u(\cdot+s)$. The Fourier transform $\mathcal{F}$ of
{prf:ref}`thm-fourier-plancherel` is unitary, and by {prf:ref}`thm-fourier-tempered` a function $u\in L^2(\mathbb{R})$ belongs to $W^{1,2}(\mathbb{R})$ if and only if $\xi\widehat u\in L^2(\mathbb{R})$, and then $\widehat{Pu}=\xi\widehat u$. So $\mathcal{F}P\mathcal{F}^{-1}$ is the multiplication by $\xi$. It follows that

$$
E_P(B)=\mathcal{F}^{-1}M_{1_B}\mathcal{F},\qquad f(P)=\mathcal{F}^{-1}M_f\mathcal{F}.
$$

The spectrum of $P$ is $\mathbb{R}$, it is equal to the essential spectrum, and $P$ has no eigenvalues.

The operator $P^2$ is $-u''$ on the space $W^{2,2}(\mathbb{R})$ of the functions with $\xi^2\widehat u\in L^2(\mathbb{R})$. It is self-adjoint by {prf:ref}`thm-unbounded-functional-calculus`(1), and by {prf:ref}`prop-spectral-measure-spectrum`(4) its spectrum is $[0,\infty)$. It has no eigenvalues either. In quantum mechanics $P$ is the
momentum and $\frac12P^2$ the kinetic energy of a particle of mass $1$ on a line, in units with $\hbar=1$. For a unit vector $u$ the measure $\mu_u$ is the probability distribution of the measured values of the momentum in the state $u$.
:::

% history

The spectral theorem for bounded self-adjoint operators goes back to Hilbert's work of 1906 on
quadratic forms in infinitely many variables. Its history is described on
[](#sec-spectral-theorem). Von Neumann's paper of 1929 extended the theorem to unbounded
self-adjoint operators, and the operators of quantum mechanics are of this kind. The paper credits
E. Schmidt with the notion of a self-adjoint operator, and with the insight that exactly these
operators among the symmetric ones have a spectral measure (p. 62 of
{cite}`vonNeumann1929Operators`). According to the historical note of Bourbaki
(pp. V.524–V.527 of {cite}`Bourbaki2023Spectral`), Stone obtained similar results at the same time, and his book
{cite:p}`Stone1932` helped to make the theory widely known. The note also describes the earlier work on unbounded
operators, above all that of Carleman of 1923, and mentions that Halmos put the emphasis on
multiplication operators. According to the same note, Weyl showed in 1909 that the essential
spectra of two bounded quadratic forms agree if their difference is compact. According to the
notes of Schmüdgen, the min-max principle was first stated by Fischer for spaces of finite
dimension, and Courant and Weyl discovered its use in applications (Section 12.5 of
{cite}`Schmudgen2012`).

The criterion for self-adjointness, the multiplication form, and the bounded functions of $A$ are
in Chapter VIII of Reed and Simon {cite:p}`ReedSimon1980`. Our presentation of the integrals and
of the spectrum follows Schmüdgen {cite:p}`Schmudgen2012`, who constructs the integral from
bounded functions, while we use multiplication operators, and who proves the spectral theorem by
means of the bounded transform. The same rules are in Rudin {cite:p}`Rudin1991`. There the
spectral theorem is proved for unbounded normal operators.

% formalisation-note

Mathlib has partially defined operators and their adjoints, in `Mathlib/Analysis/InnerProductSpace/LinearPMap.lean`, but no spectral theorem for them. The theorem is in Tau Ceti, by the Tau Ceti contributors. Projection-valued measures on measurable spaces, the integrals of bounded and of unbounded functions, their adjoints, sums, and products are in
the folder `TauCeti/Analysis/InnerProductSpace/ProjValMeasure`. The spectral measure of a self-adjoint partially defined operator, its uniqueness, the formula $A=\int t\,dE_A$, and the bounded operators that commute with it are in `TauCeti/Analysis/InnerProductSpace/LinearPMap/ProjValMeasure`, and the criterion for self-adjointness is in
`SymmetricSpectrum.lean` and `SelfAdjoint.lean` of the folder `LinearPMap`. That folder also treats the infimum of the spectrum, operators with compact resolvent, diagonal operators, and in `BoundedTransform.lean` the bounded transform. The inversion formula of Stieltjes, which is the scalar form of Stone's formula, is in `TauCeti/MeasureTheory/Measure/ResolventTransform/Inversion.lean`.
For quadratic forms whose domain is compactly included in the space there is a min-max principle in the file `CourantFischer.lean` of the folder `TauCeti/Analysis/InnerProductSpace/Variational`.

The multiplication form of the theorem, the inverse of the bounded transform, Stone's formula for the spectral projections, the essential spectrum and Weyl's criterion for it, the min-max principle for operators with essential spectrum, and the operator $-i\,d/dx$ on
the line as a self-adjoint operator with its spectral measure were not found in Mathlib or in Tau Ceti.
