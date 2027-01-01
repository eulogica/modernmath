(sec-self-adjoint-extensions)=
# Self-adjoint extensions of symmetric operators

A symmetric operator on a Hilbert space, such as $-i\,d/dx$ on functions that vanish near the boundary of an interval, has in general many self-adjoint extensions,
exactly one, or none. Two dimensions decide which case occurs: those of the kernels of $T^*-i$ and $T^*+i$. If they agree, the self-adjoint extensions of $T$ correspond to the unitary operators from
one kernel onto the other. On $L^2([0,1])$ these extensions of $-i\,d/dx$ are given by the boundary conditions $u(1)=\theta u(0)$ with $|\theta|=1$, while on $L^2((0,\infty))$ the operator has no self-adjoint extension.

This page contains the following statements.

* {prf:ref}`thm-double-adjoint`: the double adjoint is the closure.
* {prf:ref}`def-essentially-self-adjoint`: self-adjoint extensions, essentially self-adjoint operators, and cores.
* {prf:ref}`prop-essentially-self-adjoint`: extensions lie between $T$ and $T^*$, and when there is only one closed one.
* {prf:ref}`def-deficiency-indices`: deficiency subspaces and deficiency indices.
* {prf:ref}`prop-deficiency-indices-constant`: the dimension of the deficiency subspaces is locally constant.
* {prf:ref}`cor-essentially-self-adjoint-real-point`: a criterion for essential self-adjointness with one real number.
* {prf:ref}`thm-spectrum-symmetric-operators`: the four possible spectra of a closed symmetric operator.
* {prf:ref}`thm-cayley-transform`: the Cayley transform.
* {prf:ref}`thm-von-neumann-formula`: von Neumann's formula for the domain of $T^*$.
* {prf:ref}`thm-von-neumann-extensions`: all closed symmetric and all self-adjoint extensions.
* {prf:ref}`cor-conjugation-extensions`: operators that commute with a conjugation.
* {prf:ref}`thm-friedrichs-extension`: the Friedrichs extension of an operator that is bounded below.
* {prf:ref}`ex-momentum-interval`: the momentum operator on an interval.
* {prf:ref}`ex-momentum-half-line`: the momentum operator on a half-line.
* {prf:ref}`ex-second-derivative-half-line`: the second derivative on a half-line.

Throughout, $H\neq0$ is a complex Hilbert space, and operators on $H$ may be only partially defined ({prf:ref}`def-partially-defined-operator`). A symmetric operator is densely defined
({prf:ref}`def-unbounded-self-adjoint`). The dimension of a closed subspace of $H$ is the cardinality of its orthonormal bases ({prf:ref}`prop-hilbert-dimension`). A symmetric operator $T$ is closable, and we write $\overline T$ for its closure.

(sec-sae-closure)=
## The closure and the double adjoint

:::{prf:theorem} Double adjoint
:label: thm-double-adjoint

Let $H$ and $K$ be Hilbert spaces, and let $T$ be a densely defined partially defined operator from $H$ to $K$.

1. The operator $T$ is closable if and only if $T^*$ is densely defined.
1. If $T$ is closable, then $\overline T=T^{**}$ and $(\overline T)^*=T^*$.
:::

:::{prf:proof}
Let $V(x,y)=(y,-x)$ for $(x,y)\in H\times K$, and let $V'(y,x)=(x,-y)$ for $(y,x)\in K\times H$. These maps preserve inner products, and $V'V=-I$. By {prf:ref}`thm-unbounded-adjoint-closed` we have
$G(T^*)=V(G(T))^\perp$. So

$$
\bigl(V'G(T^*)\bigr)^\perp=\bigl((V'VG(T))^\perp\bigr)^\perp=\overline{G(T)}.\tag{G}
$$

If $T^*$ is densely defined, then the left-hand side is $G(T^{**})$ by the same theorem. So $\overline{G(T)}$ is the graph of $T^{**}$, that is, $T$ is closable and $\overline T=T^{**}$. Conversely, let $T$ be closable, and let $y\in K$ be orthogonal to $D(T^*)$. Then $(0,y)$ is orthogonal to all
vectors $(T^*k,-k)$ with $k\in D(T^*)$, and these form $V'G(T^*)$. By (G) we have $(0,y)\in\overline{G(T)}=G(\overline T)$, and so $y=0$. Finally $V(G(\overline T))^\perp=\overline{V(G(T))}^\perp=V(G(T))^\perp$, which means that $(\overline T)^*=T^*$.
:::

:::{prf:definition} Self-adjoint extensions, essential self-adjointness, cores
:label: def-essentially-self-adjoint

Let $T$ be a symmetric operator on $H$. A *self-adjoint extension* of $T$ is a self-adjoint operator $A$ on $H$ with $T\subseteq A$. The operator $T$ is *essentially self-adjoint* if its closure $\overline T$ is self-adjoint. A subspace $D$ of the domain of a closed operator $S$ is a
*core* of $S$ if $S$ is the closure of its restriction to $D$.
:::

So a dense subspace $D\subseteq D(A)$ is a core of a self-adjoint operator $A$ if and only if the restriction of $A$ to $D$ is essentially self-adjoint, by part (2) of the following proposition.

:::{prf:proposition} Extensions and essential self-adjointness
:label: prop-essentially-self-adjoint

Let $T$ be a symmetric operator on $H$.

1. If $S$ is a symmetric operator with $T\subseteq S$, then $T\subseteq S\subseteq S^*\subseteq T^*$. In particular, every self-adjoint extension of $T$ is a restriction of $T^*$ and an extension of $\overline T$.
1. A self-adjoint operator $A$ has no symmetric extension other than $A$.
1. Let $\lambda\in\mathbb{C}\setminus\mathbb{R}$. The following are equivalent:
   - (a) $T$ is essentially self-adjoint;
   - (b) $T^*$ is symmetric;
   - (c) $\ker(\lambda-T^*)=\ker(\overline\lambda-T^*)=0$;
   - (d) the ranges of $\lambda-T$ and $\overline\lambda-T$ are dense in $H$.

   In this case $\overline T=T^*$ is the only self-adjoint extension of $T$.
:::

:::{prf:proof}
(1) If $T\subseteq S$, then $S^*\subseteq T^*$ by the definition of the adjoint, and $S\subseteq S^*$ by {prf:ref}`prop-symmetric-operators`. A self-adjoint operator is closed.

(2) If $A$ is self-adjoint and $S$ is a symmetric extension of $A$, then $S\subseteq A^*=A$ by (1).

(3) (a)$\Rightarrow$(b): By {prf:ref}`thm-double-adjoint`, $T^*=(\overline T)^*=\overline T$ is self-adjoint. (b)$\Rightarrow$(a): We have $T^*\subseteq T^{**}=\overline T\subseteq T^*$. So $\overline T=T^*=(\overline T)^*$. (a)$\Leftrightarrow$(c): The operator $\overline T$ is closed and symmetric,
and $(\overline T)^*=T^*$. So this is {prf:ref}`thm-self-adjointness-criterion`. (c)$\Leftrightarrow$(d): A vector $y$ is orthogonal to the range of $\lambda-T$ if and only if $\langle Tx,y\rangle=\langle x,\overline\lambda y\rangle$ for all $x\in D(T)$, that is, $y\in\ker(\overline\lambda-T^*)$. The same holds with
$\overline\lambda$ in the place of $\lambda$.

If (a) holds and $A$ is a self-adjoint extension of $T$, then $\overline T\subseteq A$ by (1), and $A=\overline T$ by (2).
:::

(sec-sae-deficiency)=
## Deficiency indices and the spectrum

:::{prf:definition} Deficiency subspaces and indices
:label: def-deficiency-indices

Let $T$ be a symmetric operator on $H$. For $\lambda\in\mathbb{C}\setminus\mathbb{R}$ the *deficiency subspace* of $T$ at $\lambda$ is

$$
N_\lambda(T)=\ker(\lambda-T^*)=\bigl\{(\overline\lambda-T)x:x\in D(T)\bigr\}^\perp.
$$

The numbers $n_+(T)=\dim N_i(T)$ and $n_-(T)=\dim N_{-i}(T)$ are the *deficiency indices* of $T$. They are finite, or infinite cardinal numbers.
:::

Since $T^*=(\overline T)^*$, the operators $T$ and $\overline T$ have the same deficiency subspaces.

:::{prf:proposition} Invariance of the deficiency indices
:label: prop-deficiency-indices-constant

Let $T$ be a symmetric operator on $H$. Let $\pi(T)$ be the set of the numbers $\lambda\in\mathbb{C}$ for which there is $c>0$ with $\|(\lambda-T)x\|\geq c\|x\|$ for all $x\in D(T)$.

1. The set $\pi(T)$ is open and contains $\mathbb{C}\setminus\mathbb{R}$. The dimension of the orthogonal complement of $(\lambda-T)D(T)$ is constant on every connected component of $\pi(T)$.
1. We have $\dim N_\lambda(T)=n_+(T)$ if $\operatorname{Im}\lambda>0$, and $\dim N_\lambda(T)=n_-(T)$ if $\operatorname{Im}\lambda<0$.
1. If $\pi(T)$ contains a real number, then $n_+(T)=n_-(T)$. This is the case if there is $\gamma\in\mathbb{R}$ with $\langle Tx,x\rangle\geq\gamma\|x\|^2$ for all $x\in D(T)$.
:::

:::{prf:proof}
*A remark on dimensions.* Let $M$ and $N$ be closed subspaces of $H$ with $M\cap N^\perp=0$. Then $\dim M\leq\dim N$. Indeed, let $P$ and $Q$ be the projections onto $M$ and $N$. The restriction of $Q$ to $M$ is injective. This proves the claim if $N$ has finite dimension. Let $N$ have an infinite orthonormal
basis $(e_j)_{j\in J}$, and let $(f_k)_{k\in K}$ be an orthonormal basis of $M$. For $k\in K$ we have $Qf_k\neq0$, so there is $j\in J$ with $\langle f_k,e_j\rangle\neq0$. For every $j$ this holds for at most countably many $k$. So $K$ has at most the cardinality of $J$.

(1) By {prf:ref}`thm-self-adjointness-criterion`, $\mathbb{C}\setminus\mathbb{R}\subseteq\pi(T)$. Let $\lambda\in\pi(T)$ with the constant $c$, and let $|\kappa-\lambda|<c/2$. Then $\|(\kappa-T)x\|\geq(c-|\kappa-\lambda|)\|x\|\geq\frac c2\|x\|$ for all $x\in D(T)$. So $\pi(T)$ is open. The inequalities hold for $\overline T$ too,
and the closure of $(\lambda-T)D(T)$ contains $(\lambda-\overline T)D(\overline T)$. So we may suppose that $T$ is closed. Then the ranges $R_\lambda=(\lambda-T)D(T)$ and $R_\kappa$ are closed ({prf:ref}`prop-decomposition-of-the-spectrum`(2)). Let $y\in R_\kappa^\perp$ be orthogonal to $R_\lambda^\perp$. Then
$y=(\lambda-T)x$ for some $x\in D(T)$, and

$$
0=\langle(\kappa-T)x,y\rangle=\langle y+(\kappa-\lambda)x,y\rangle ,\qquad\text{so}\quad\|y\|\leq|\kappa-\lambda|\,\|x\|\leq\frac{|\kappa-\lambda|}c\|y\| .
$$

Hence $y=0$. If we exchange $\lambda$ and $\kappa$, the same argument applies with the constant $c-|\kappa-\lambda|>|\kappa-\lambda|$. By the remark, $R_\lambda^\perp$ and $R_\kappa^\perp$ have the same dimension. So the dimension is locally constant on $\pi(T)$.

(2) This follows from (1), because $N_\lambda(T)=R_{\overline\lambda}^\perp$ and the two open half-planes are connected.

(3) If $\pi(T)$ contains a real number, it contains a disc around it. So the two half-planes lie in the same component of $\pi(T)$. If $\langle Tx,x\rangle\geq\gamma\|x\|^2$ for all $x\in D(T)$ and $\lambda<\gamma$, then $\|(T-\lambda)x\|\,\|x\|\geq\langle(T-\lambda)x,x\rangle\geq(\gamma-\lambda)\|x\|^2$. So $\lambda\in\pi(T)$.
:::

:::{prf:corollary} Operators that are bounded below
:label: cor-essentially-self-adjoint-real-point

Let $T$ be a symmetric operator on $H$ such that the set $\pi(T)$ of {prf:ref}`prop-deficiency-indices-constant` contains a real number. For every $\lambda\in\pi(T)$ the following are equivalent:

- (a) $T$ is essentially self-adjoint;
- (b) the range of $\lambda-T$ is dense in $H$;
- (c) $\ker(\overline\lambda-T^*)=0$.

In particular, let $\langle Tx,x\rangle\geq0$ for all $x\in D(T)$. Then $T$ is essentially self-adjoint if and only if the range of $I+T$ is dense in $H$, and $T$ is self-adjoint if and only if $I+T$ maps $D(T)$ onto $H$.
:::

:::{prf:proof}
By {prf:ref}`prop-deficiency-indices-constant`(1) the set $\pi(T)$ is open and contains $\mathbb{C}\setminus\mathbb{R}$. So every real number in $\pi(T)$ is the centre of a disc in $\pi(T)$, and $\pi(T)$ is connected. Hence the dimension of the space
$\bigl((\lambda-T)D(T)\bigr)^\perp=\ker(\overline\lambda-T^*)$ is the same for all $\lambda\in\pi(T)$. If it is $0$ for one $\lambda\in\pi(T)$, then it is $0$ for $i$ and $-i$, and $T$ is essentially self-adjoint by {prf:ref}`prop-essentially-self-adjoint`(3). Conversely, if $T$ is essentially self-adjoint, then it is $0$ for $\lambda=i$. So (a), (b), and (c) are equivalent.

Now let $\langle Tx,x\rangle\geq0$ for all $x\in D(T)$. Then $\|(I+T)x\|\,\|x\|\geq\langle(I+T)x,x\rangle\geq\|x\|^2$, so $-1\in\pi(T)$, and the first claim follows. The same inequality holds for $\overline T$, so $I+\overline T$ is injective. If $I+T$ maps $D(T)$ onto $H$, then $T$ is essentially self-adjoint, and $T=\overline T$ because $I+\overline T$ is injective. So $T$ is self-adjoint. Conversely, let $T$ be
self-adjoint. Then it is closed, and so the range of $I+T$ is closed ({prf:ref}`prop-decomposition-of-the-spectrum`(2)). It is also dense.
:::

:::{prf:theorem} Spectrum of a closed symmetric operator
:label: thm-spectrum-symmetric-operators

Let $T$ be a closed symmetric operator on $H$.

1. If $n_+(T)=n_-(T)=0$, then $\sigma(T)\subseteq\mathbb{R}$.
1. If $n_+(T)\neq0=n_-(T)$, then $\sigma(T)=\{\lambda:\operatorname{Im}\lambda\leq0\}$.
1. If $n_+(T)=0\neq n_-(T)$, then $\sigma(T)=\{\lambda:\operatorname{Im}\lambda\geq0\}$.
1. If $n_+(T)\neq0\neq n_-(T)$, then $\sigma(T)=\mathbb{C}$.

So $T$ is self-adjoint if and only if $\sigma(T)\subseteq\mathbb{R}$.
:::

:::{prf:proof}
Let $\operatorname{Im}\lambda\neq0$. By {prf:ref}`thm-self-adjointness-criterion` the operator $\lambda-T$ is bounded below, so its range is closed. Hence $\lambda\in\rho(T)$ if and only if the orthogonal complement $N_{\overline\lambda}(T)$ of the range is $0$. By {prf:ref}`prop-deficiency-indices-constant`(2) the open upper half-plane is contained in $\rho(T)$ if $n_-(T)=0$,
and in $\sigma(T)$ if $n_-(T)\neq0$. The same holds for the open lower half-plane and $n_+(T)$. Since $\sigma(T)$ is closed, this proves (1) to (4). By {prf:ref}`thm-self-adjointness-criterion` the operator $T$ is self-adjoint if and only if $n_+(T)=n_-(T)=0$.
:::

(sec-sae-cayley)=
## The Cayley transform

The function $t\mapsto(t-i)/(t+i)$ maps the real line bijectively onto the unit circle without the point $1$. The Cayley transform does the same with operators.

:::{prf:theorem} Cayley transform
:label: thm-cayley-transform

1. Let $T$ be a symmetric operator on $H$. There is exactly one linear map $U_T$ from the range of $T+i$ onto the range of $T-i$ with
   $$
   U_T(T+i)x=(T-i)x\qquad(x\in D(T)).
   $$
   It is isometric. The operator $I-U_T$ is injective with the range $D(T)$, and $T=i(I+U_T)(I-U_T)^{-1}$.
1. The map $T\mapsto U_T$ is a bijection from the set of the symmetric operators on $H$ onto the set of the linear isometries $U$ from a subspace $D(U)$ of $H$ into $H$ for which the range of $I-U$ is dense in $H$. We have $S\subseteq T$ if and only if $U_S\subseteq U_T$. The operator $T$ is closed if and only if the domain of $U_T$ is closed.
1. A symmetric operator $T$ is self-adjoint if and only if $U_T$ is a unitary operator on $H$. A unitary operator $U$ on $H$ is of the form $U_T$ with a self-adjoint $T$ if and only if $1$ is not an eigenvalue of $U$.
:::

:::{prf:proof}
(1) For $x\in D(T)$ the number $\langle Tx,x\rangle$ is real, so $\|(T\pm i)x\|^2=\|Tx\|^2+\|x\|^2$. Hence $U_T$ is well defined, linear, and isometric. For $y=(T+i)x$ we have $(I-U_T)y=2ix$ and $(I+U_T)y=2Tx$. This proves the other claims.

(2) By (1), $T$ is determined by $U_T$. Let $U$ be a linear isometry as in (2). If $y\in D(U)$ and $Uy=y$, then $\langle y,(I-U)z\rangle=\langle y,z\rangle-\langle Uy,Uz\rangle=0$ for all $z\in D(U)$, and so $y=0$. Hence $I-U$ is injective. Let
$T=i(I+U)(I-U)^{-1}$ on the range of $I-U$. For $x=(I-U)y$ and $x'=(I-U)y'$ we have

$$
\begin{aligned}
\langle Tx,x'\rangle&=i\langle y+Uy,y'-Uy'\rangle=i\bigl(\langle Uy,y'\rangle-\langle y,Uy'\rangle\bigr),\\
\langle x,Tx'\rangle&=-i\langle y-Uy,y'+Uy'\rangle=i\bigl(\langle Uy,y'\rangle-\langle y,Uy'\rangle\bigr).
\end{aligned}
$$

So $T$ is symmetric. Moreover $(T+i)x=i(I+U)y+i(I-U)y=2iy$ and $(T-i)x=2iUy$. So $U_T=U$. The claim on extensions is clear from the formulas. The map $(x,Tx)\mapsto(T+i)x$ is an isometry of the graph of $T$, with the norm $(\|x\|^2+\|Tx\|^2)^{1/2}$, onto the domain of $U_T$. So one of these spaces is complete
if and only if the other is. This proves the last claim.

(3) By {prf:ref}`thm-self-adjointness-criterion` with $\lambda=i$ the operator $T$ is self-adjoint if and only if the domain and the range of $U_T$ are equal to $H$. Let $U$ be unitary. The orthogonal complement of the range of $I-U$ is the kernel of $I-U^*$. It is equal to the kernel of $I-U$, because $U^*y=y$ is equivalent to $y=Uy$. So the claim follows from (2).
:::

(sec-sae-von-neumann)=
## Von Neumann's description of the extensions

:::{prf:theorem} Von Neumann's formula
:label: thm-von-neumann-formula

Let $T$ be a symmetric operator on $H$. Every $w\in D(T^*)$ can be written in exactly one way as

$$
w=x+u+v\qquad\text{with }x\in D(\overline T),\ u\in N_i(T),\ v\in N_{-i}(T),
$$

and then $T^*w=\overline Tx+iu-iv$. The three spaces are pairwise orthogonal for the inner product $\langle w,w'\rangle+\langle T^*w,T^*w'\rangle$ of $D(T^*)$. For $w=x+u+v$ and $w'=x'+u'+v'$ in $D(T^*)$ we have

$$
\langle T^*w,w'\rangle-\langle w,T^*w'\rangle=2i\bigl(\langle u,u'\rangle-\langle v,v'\rangle\bigr).
$$
:::

:::{prf:proof}
We may replace $T$ by $\overline T$, which has the same adjoint. So let $T$ be closed. Let $w\in D(T^*)$. The range of $T+i$ is closed, because $T+i$ is bounded below ({prf:ref}`thm-self-adjointness-criterion` and {prf:ref}`prop-decomposition-of-the-spectrum`(2)), and its orthogonal complement is $N_i(T)$. So there are $x\in D(T)$ and $u\in N_i(T)$ with
$(T^*+i)w=(T+i)x+2iu$. Since $(T^*+i)u=2iu$, the vector $v=w-x-u$ satisfies $(T^*+i)v=0$. So $v\in N_{-i}(T)$. The formula for $T^*w$ is clear.

For $x\in D(T)$, $u\in N_i(T)$, and $v\in N_{-i}(T)$ we have

$$
\begin{aligned}
\langle x,u\rangle+\langle Tx,iu\rangle&=\langle x,u\rangle+\langle x,T^*(iu)\rangle=\langle x,u\rangle+\langle x,-u\rangle=0,\\
\langle x,v\rangle+\langle Tx,-iv\rangle&=\langle x,v\rangle+\langle x,T^*(-iv)\rangle=\langle x,v\rangle+\langle x,-v\rangle=0,\\
\langle u,v\rangle+\langle iu,-iv\rangle&=\langle u,v\rangle-\langle u,v\rangle=0.
\end{aligned}
$$

This proves the orthogonality, and hence the uniqueness of the decomposition.

Let $[w,w']$ be the left-hand side of the last formula. It vanishes if $w\in D(T)$, since $\langle Tw,w'\rangle=\langle w,T^*w'\rangle$, and if $w'\in D(T)$. So

$$
[w,w']=[u+v,u'+v']=\langle iu-iv,u'+v'\rangle-\langle u+v,iu'-iv'\rangle=2i\langle u,u'\rangle-2i\langle v,v'\rangle.
$$
:::

:::{prf:theorem} Von Neumann's theorem on extensions
:label: thm-von-neumann-extensions

Let $T$ be a symmetric operator on $H$. For a linear isometry $V$ from a closed subspace $D(V)$ of $N_i(T)$ into $N_{-i}(T)$ let $T_V$ be the restriction of $T^*$ to

$$
D(T_V)=\{x+u+Vu:x\in D(\overline T),\ u\in D(V)\},
$$

so that $T_V(x+u+Vu)=\overline Tx+iu-iVu$.

1. The map $V\mapsto T_V$ is a bijection from the set of these isometries onto the set of the closed symmetric operators $S$ on $H$ with $T\subseteq S$.
1. The deficiency subspace $N_i(T_V)$ is the orthogonal complement of $D(V)$ in $N_i(T)$, and $N_{-i}(T_V)$ is the orthogonal complement of the range of $V$ in $N_{-i}(T)$. In particular $T_V$ is self-adjoint if and only if $V$ is a unitary operator from $N_i(T)$ onto $N_{-i}(T)$.
1. The operator $T$ has a self-adjoint extension if and only if $n_+(T)=n_-(T)$. It has exactly one if and only if $n_+(T)=n_-(T)=0$, that is, if and only if it is essentially self-adjoint.
1. The operator $\overline T$ has no symmetric extension other than $\overline T$ if and only if $n_+(T)=0$ or $n_-(T)=0$.
:::

:::{prf:proof}
We may suppose that $T$ is closed. Let $[w,w']=\langle T^*w,w'\rangle-\langle w,T^*w'\rangle$ for $w,w'\in D(T^*)$.

(1) Let $V$ be an isometry as in the theorem. By {prf:ref}`thm-von-neumann-formula` we have $[w,w']=2i(\langle u,u'\rangle-\langle Vu,Vu'\rangle)=0$ for $w=x+u+Vu$ and $w'=x'+u'+Vu'$. So $T_V$ is symmetric. For the norm $\|w\|_1=(\|w\|^2+\|T^*w\|^2)^{1/2}$ we have
$\|x+u+Vu\|_1^2=\|x\|_1^2+4\|u\|^2$ by the orthogonality. The spaces $D(T)$, with this norm, and $D(V)$ are complete. So $D(T_V)$ is complete for this norm, that is, $T_V$ is closed. The uniqueness of the decomposition shows that $V$ is determined by $T_V$.

Let $S$ be a closed symmetric extension of $T$. Then $T\subseteq S\subseteq T^*$ by {prf:ref}`prop-essentially-self-adjoint`(1). If $x+u+v\in D(S)$ is decomposed as in {prf:ref}`thm-von-neumann-formula`, then $u+v\in D(S)$, and $0=[u+v,u+v]=2i(\|u\|^2-\|v\|^2)$. So the pairs $(u,v)\in N_i(T)\times N_{-i}(T)$ with $u+v\in D(S)$ form a
linear subspace on which $\|u\|=\|v\|$. It is the graph of a linear isometry $V$ on a subspace $D(V)$ of $N_i(T)$, and $S$ is the restriction of $T^*$ to the vectors $x+u+Vu$. Since $S$ is closed, the formula for $\|x+u+Vu\|_1$ shows that $D(V)$ is complete. So $S=T_V$.

(2) We have $(T_V+i)(x+u+Vu)=(T+i)x+2iu$. So the range of $T_V+i$ is the orthogonal sum of the range of $T+i$ and $D(V)$. Its orthogonal complement $N_i(T_V)$ is the orthogonal complement of $D(V)$ in $N_i(T)$. In the same way $(T_V-i)(x+u+Vu)=(T-i)x-2iVu$ gives the second claim. By {prf:ref}`thm-self-adjointness-criterion` the operator $T_V$ is self-adjoint if and only if both
complements are $0$.

(3) By (1) and (2) the self-adjoint extensions of $T$ correspond to the unitary operators from $N_i(T)$ onto $N_{-i}(T)$. They exist if and only if the dimensions agree ({prf:ref}`prop-hilbert-dimension`). If the dimensions agree and are not $0$, and if $V$ is one of these operators, then $-V$ is another one. If they are $0$, then $T$ is essentially self-adjoint by {prf:ref}`prop-essentially-self-adjoint`(3).

(4) If $S$ is a symmetric extension of $T$, then so is $\overline S$. So the claim means that there is no isometry $V$ with $D(V)\neq0$ if and only if one of the spaces is $0$. If both are different from $0$, we can take $D(V)$ of dimension $1$.
:::

If $n_+(T)=n_-(T)=n$ is finite, a choice of orthonormal bases identifies the set of the self-adjoint extensions with the group $U(n)$ of the unitary matrices.

A *conjugation* on $H$ is a map $C\colon H\to H$ with $C(\alpha x+y)=\overline\alpha Cx+Cy$, $C^2x=x$, and $\langle Cx,Cy\rangle=\langle y,x\rangle$ for all $x,y\in H$ and $\alpha\in\mathbb{C}$. An example is the map $u\mapsto\overline u$ on $L^2(\mu)$.

:::{prf:corollary} Operators that commute with a conjugation
:label: cor-conjugation-extensions

Let $T$ be a symmetric operator on $H$, and let $C$ be a conjugation on $H$ with $Cx\in D(T)$ and $TCx=CTx$ for all $x\in D(T)$. Then $n_+(T)=n_-(T)$. So $T$ has a self-adjoint extension.
:::

:::{prf:proof}
Let $\lambda\in\mathbb{C}\setminus\mathbb{R}$ and $y\in N_\lambda(T)$. For $x\in D(T)$ we have

$$
\begin{aligned}
\langle Tx,Cy\rangle&=\langle y,CTx\rangle=\langle y,TCx\rangle=\langle T^*y,Cx\rangle\\
&=\langle\lambda y,Cx\rangle=\langle x,C(\lambda y)\rangle=\langle x,\overline\lambda Cy\rangle.
\end{aligned}
$$

So $Cy\in N_{\overline\lambda}(T)$. Hence $C$ maps $N_i(T)$ into $N_{-i}(T)$ and $N_{-i}(T)$ into $N_i(T)$. Since $C^2=I$, these maps are bijective, and $C$ maps orthonormal bases to orthonormal bases.
:::

By {prf:ref}`prop-deficiency-indices-constant`(3) a symmetric operator that is bounded below also has self-adjoint extensions. One of them has the same lower bound.

:::{prf:theorem} Friedrichs extension
:label: thm-friedrichs-extension

Let $T$ be a symmetric operator on $H$, and let $\gamma\in\mathbb{R}$ with $\langle Tx,x\rangle\geq\gamma\|x\|^2$ for all $x\in D(T)$. Let $Q$ be the set of all $x\in H$ for which there are $x_n\in D(T)$ with $x_n\to x$ and $\langle T(x_n-x_m),x_n-x_m\rangle\to0$ for $n,m\to\infty$. Then the restriction $T_F$ of $T^*$ to $D(T^*)\cap Q$ is a self-adjoint extension of $T$, and $\langle T_Fx,x\rangle\geq\gamma\|x\|^2$ for all
$x\in D(T_F)$. It is the only self-adjoint extension of $T$ whose domain is contained in $Q$.
:::

:::{prf:proof}
Let $S=T+(1-\gamma)I$ on $D(T)$. Then $\langle x,y\rangle_Q=\langle Sx,y\rangle$ is an inner product on $D(T)$ with $\|x\|_Q\geq\|x\|$. Let $(x_n)$ be a Cauchy sequence for $\|\cdot\|_Q$ with $x_n\to0$ in $H$. Then $\|x_n\|_Q\to0$. Indeed, for $\varepsilon>0$ there is $n_0$ with $\|x_n-x_m\|_Q\leq\varepsilon$ for $n,m\geq n_0$, and then

$$
\|x_n\|_Q^2=\langle x_n,x_n-x_m\rangle_Q+\langle Sx_n,x_m\rangle\leq\varepsilon\|x_n\|_Q+\|Sx_n\|\,\|x_m\| .
$$

For $m\to\infty$ we get $\|x_n\|_Q\leq\varepsilon$. So the extension of the inclusion $D(T)\to H$ to the completion of $D(T)$ for $\|\cdot\|_Q$ is injective. Its image is $Q$. Hence $Q$ is a Hilbert space with an inner product $\langle\cdot,\cdot\rangle_Q$ that extends the one of $D(T)$, the subspace $D(T)$ is dense in it, and $\|x\|_Q\geq\|x\|$ for $x\in Q$. By continuity

$$
\langle v,x\rangle_Q=\langle Sv,x\rangle\qquad\text{for }v\in D(T)\text{ and }x\in Q.\tag{Q}
$$

For $h\in H$ the functional $v\mapsto\langle v,h\rangle$ on $Q$ is bounded with norm at most $\|h\|$. By {prf:ref}`thm-riesz-frechet` there is exactly one $Bh\in Q$ with $\langle v,Bh\rangle_Q=\langle v,h\rangle$ for all $v\in Q$, and $\|Bh\|\leq\|Bh\|_Q\leq\|h\|$. The map $B\colon H\to H$ is linear. It is self-adjoint, because
$\langle Bh,k\rangle=\langle Bh,Bk\rangle_Q=\overline{\langle Bk,Bh\rangle_Q}=\overline{\langle Bk,h\rangle}=\langle h,Bk\rangle$. If $Bh=0$, then $h$ is orthogonal to the dense subspace $Q$ of $H$. So $B$ is injective, and its range, whose orthogonal complement is $\ker B$, is dense. The operator $B^{-1}$ on $BH$ is self-adjoint: it is symmetric, and if $y\in D((B^{-1})^*)$ and
$z=(B^{-1})^*y$, then $\langle h,y\rangle=\langle Bh,z\rangle=\langle h,Bz\rangle$ for all $h\in H$, so $y=Bz\in BH$. Hence $A=B^{-1}-(1-\gamma)I$ is self-adjoint with the domain $BH\subseteq Q$. For $x=Bh$ we have

$$
\langle Ax,x\rangle+(1-\gamma)\|x\|^2=\langle h,Bh\rangle=\|Bh\|_Q^2\geq\|x\|^2 .
$$

So $\langle Ax,x\rangle\geq\gamma\|x\|^2$. For $x\in D(T)$ and $v\in D(T)$ we have $\langle v,x\rangle_Q=\langle v,Sx\rangle$. By density this holds for $v\in Q$, so $x=BSx$. Hence $x\in D(A)$ and $Ax=Tx$. So $A$ is a self-adjoint extension of $T$.

By {prf:ref}`prop-essentially-self-adjoint`(1) we have $A\subseteq T^*$, and so $A\subseteq T_F$. Let $x\in D(T^*)\cap Q$ and $h=T^*x+(1-\gamma)x$. For $v\in D(T)$ we get $\langle v,Bh\rangle_Q=\langle v,h\rangle=\langle Sv,x\rangle=\langle v,x\rangle_Q$ by (Q). So $x=Bh\in D(A)$. Hence $T_F=A$. If $A'$ is a self-adjoint extension of $T$ with $D(A')\subseteq Q$, then
$A'\subseteq T_F$, and $A'=T_F$ by {prf:ref}`prop-essentially-self-adjoint`(2).
:::

(sec-sae-examples)=
## Examples

:::{prf:example} Momentum on an interval
:label: ex-momentum-interval

On $H=L^2([0,1])$ let $W$ be the space of the absolutely continuous functions $u$ with $u'\in L^2([0,1])$, and let $Tu=-iu'$ with the domain $\{u\in W:u(0)=u(1)=0\}$. This operator is closed ({prf:ref}`ex-parts-spectrum-differentiation`) and densely defined. For $u,w\in W$ integration by parts gives

$$
\langle-iu',w\rangle-\langle u,-iw'\rangle=-i\bigl(u(1)\overline{w(1)}-u(0)\overline{w(0)}\bigr).\tag{B}
$$

So $T$ is symmetric.

*The adjoint* is $T^*w=-iw'$ with the domain $W$. By (B) it extends this operator. Let $w\in D(T^*)$ and $z=T^*w$, and let $g(x)=\int_0^xz(t)\,dt$. For all $u\in D(T)$ we have $\langle-iu',w\rangle=\langle u,g'\rangle=-\langle u',g\rangle$, that is, $\langle u',iw+g\rangle=0$. The functions $u'$ with $u\in D(T)$ are all functions in
$L^2([0,1])$ that are orthogonal to the constant function $1$. So $iw+g$ is constant. Hence $w\in W$ and $z=g'=-iw'$.

*The deficiency subspaces.* The equation $-iw'=\lambda w$ has the solutions $w(x)=ce^{i\lambda x}$. So $n_+(T)=n_-(T)=1$.

*The self-adjoint extensions* are the operators $T_\theta u=-iu'$ with the domains

$$
D(T_\theta)=\{u\in W:u(1)=\theta u(0)\},\qquad\theta\in\mathbb{C},\ |\theta|=1 .
$$

By (B) these operators are symmetric. By {prf:ref}`ex-parts-spectrum-differentiation`(3) the spectrum of $T_\theta$ is $\{\alpha+2\pi k:k\in\mathbb{Z}\}$ if $\theta=e^{i\alpha}$, and it consists of eigenvalues with the eigenvectors $e^{i(\alpha+2\pi k)x}$. So $T_\theta$ is self-adjoint by {prf:ref}`thm-spectrum-symmetric-operators`. Conversely, let $A$ be a self-adjoint extension of $T$. Since $T$ is not
self-adjoint, there is $w\in D(A)\setminus D(T)$. By (B) we have $|w(1)|=|w(0)|$, and this number is not $0$. Let $\theta=w(1)/w(0)$. For $u\in D(A)$, formula (B) gives $u(1)\overline{w(1)}=u(0)\overline{w(0)}$, and so $u(1)=\theta u(0)$. Hence $A\subseteq T_\theta$, and $A=T_\theta$ by {prf:ref}`prop-essentially-self-adjoint`(2).
:::

:::{prf:example} Momentum on a half-line
:label: ex-momentum-half-line

On $H=L^2((0,\infty))$ let $Tu=-iu'$ with the domain $\{u\in W^{1,2}((0,\infty)):u(0)=0\}$. By {prf:ref}`thm-sobolev-one-variable` the functions in $W^{1,2}((0,\infty))$ are continuous on $[0,\infty)$ and absolutely continuous on compact intervals, and $u\mapsto u(0)$ is continuous for the norm of $W^{1,2}$. So $T$ is closed. If $u,w\in W^{1,2}((0,\infty))$, then
$u\overline w$ and $(u\overline w)'=u'\overline w+u\overline{w'}$ are integrable. So $u\overline w$ has a limit at $\infty$, which is $0$, and

$$
\int_0^\infty\bigl(u'\overline w+u\overline{w'}\bigr)\,dx=-u(0)\overline{w(0)}.\tag{H}
$$

Hence $T$ is symmetric, and its adjoint extends $w\mapsto-iw'$ on $W^{1,2}((0,\infty))$. Conversely, if $w\in D(T^*)$ and $z=T^*w$, then $\langle-i\varphi',w\rangle=\langle\varphi,z\rangle$ for all smooth functions $\varphi$ with compact support in $(0,\infty)$. This means that $iz$ is the weak derivative of $w$. So $w\in W^{1,2}((0,\infty))$ and $T^*w=-iw'$.

The solutions $ce^{i\lambda x}$ of $-iw'=\lambda w$ belong to $L^2((0,\infty))$ for $\operatorname{Im}\lambda>0$, and for $\operatorname{Im}\lambda<0$ only if $c=0$. So $n_+(T)=1$ and $n_-(T)=0$. By {prf:ref}`thm-von-neumann-extensions` and {prf:ref}`thm-spectrum-symmetric-operators` the operator $T$ has no self-adjoint extension, it has no symmetric extension other than $T$, and
$\sigma(T)=\{\lambda:\operatorname{Im}\lambda\leq0\}$. So there is no self-adjoint momentum operator for a particle on a half-line. On the whole line $-i\,d/dx$ is self-adjoint with the domain $W^{1,2}(\mathbb{R})$ ({prf:ref}`ex-momentum-operator-line`).
:::

:::{prf:example} Second derivative on a half-line
:label: ex-second-derivative-half-line

On $H=L^2((0,\infty))$ let $W^{2,2}$ be the space of the functions $u$ with $u,u',u''\in L^2((0,\infty))$. Let $Tu=-u''$ with the domain $\{u\in W^{2,2}:u(0)=u'(0)=0\}$. By formula (H) of {prf:ref}`ex-momentum-half-line`, for $u,w\in W^{2,2}$

$$
\langle-u'',w\rangle-\langle u,-w''\rangle=u'(0)\overline{w(0)}-u(0)\overline{w'(0)}.\tag{S}
$$

For $u\in D(T)$ formula (H) also gives $\langle Tu,u\rangle=\|u'\|^2\geq0$. So $T$ is symmetric and bounded below by $0$, and it commutes with the conjugation $u\mapsto\overline u$.

*The adjoint* is $T^*w=-w''$ with the domain $W^{2,2}$. By (S) it extends this operator. Let $w\in D(T^*)$ and $z=T^*w$. With test functions we see that $-z$ is the second weak derivative $w''$ of $w$. We extend $w+z$ by $0$ to a function $g\in L^2(\mathbb{R})$. By {prf:ref}`ex-momentum-operator-line` there is
$v\in W^{2,2}(\mathbb{R})$ with $v-v''=g$. The function $h=w-v$ on $(0,\infty)$ satisfies $h''=h$. So $(e^{-x}(h'+h))'=0$, and $h'+h=ae^x$ for a constant $a$. Then $(e^xh)'=ae^{2x}$, and $h=\frac a2e^x+be^{-x}$ for a constant $b$. Since $h\in L^2((0,\infty))$, we get $a=0$. So $w=v+be^{-x}\in W^{2,2}$. Moreover $T$ is closed: the domain of $\overline T=T^{**}$ consists of functions
$u\in W^{2,2}$ with $\langle-u'',w\rangle=\langle u,-w''\rangle$ for all $w\in W^{2,2}$, and by (S) they satisfy $u(0)=u'(0)=0$, because $w(0)$ and $w'(0)$ can be prescribed.

*The deficiency indices.* Let $\lambda\in\mathbb{C}\setminus\mathbb{R}$ and $\lambda=\kappa^2$ with $\operatorname{Im}\kappa>0$. The solutions of $-w''=\lambda w$ are $ae^{i\kappa x}+be^{-i\kappa x}$, and such a function belongs to $L^2((0,\infty))$ if and only if $b=0$. So $n_+(T)=n_-(T)=1$.

*The self-adjoint extensions* are the operators $A_\alpha u=-u''$ with the domains

$$
D(A_\alpha)=\{u\in W^{2,2}:u(0)\cos\alpha=u'(0)\sin\alpha\},\qquad0\leq\alpha<\pi .
$$

For $u,w\in D(A_\alpha)$ the vectors $(u(0),u'(0))$ and $(w(0),w'(0))$ are complex multiples of the real vector $(\sin\alpha,\cos\alpha)$. So $A_\alpha$ is symmetric by (S). Let $A$ be a closed symmetric extension of $T$ with $A\neq T$. It contains a function $w\notin D(T)$, and $w'(0)\overline{w(0)}$ is real by (S). So $(w(0),w'(0))$ is a non-zero complex multiple of $(\sin\alpha,\cos\alpha)$ for exactly one $\alpha\in[0,\pi)$. For $u\in D(A)$ we get
$u'(0)\overline{w(0)}=u(0)\overline{w'(0)}$, that is, $u\in D(A_\alpha)$. Hence $A\subseteq A_\alpha$. Now $A=T_V$ for an isometry $V\neq0$ between spaces of dimension $1$, so $A$ is self-adjoint, and $A=A_\alpha$ by {prf:ref}`prop-essentially-self-adjoint`(2). For every $\alpha$ we can apply this to the closure of $A_\alpha$. It is equal to $A_\beta$ for some $\beta$, and then $\beta=\alpha$. So all $A_\alpha$ are self-adjoint.

The case $\alpha=0$ is the condition $u(0)=0$, and $\alpha=\pi/2$ is the condition $u'(0)=0$. The Friedrichs extension of $T$ is $A_0$: for the functions $x_n\in D(T)$ in {prf:ref}`thm-friedrichs-extension` the derivatives converge in $L^2$, so the limit belongs to $W^{1,2}((0,\infty))$ and vanishes at $0$. The operator $A_0$ is positive. But for $\pi/2<\alpha<\pi$ the function $e^{-\kappa x}$ with $\kappa=-\cot\alpha>0$ is an
eigenvector of $A_\alpha$ for the eigenvalue $-\kappa^2<0$. So a self-adjoint extension of a positive operator need not be positive.
:::

% history

Von Neumann {cite:p}`vonNeumann1929Operators` introduced the transform $U_T$, which is named after
Cayley, and the deficiency indices (*Defektindizes*). He proved that the extensions correspond to
isometries between the deficiency subspaces, and he called self-adjoint operators hypermaximal, a
notion that he credits to E. Schmidt. A symmetric operator can be maximal without being
self-adjoint, as the momentum on a half-line shows. According to the
notes of Schmüdgen, the method of graphs, which gives {prf:ref}`thm-double-adjoint`, was developed
in von Neumann's paper {cite:p}`vonNeumann1932Adjungierte` on adjoints (Section 3.6 of
{cite}`Schmudgen2012`).

According to the notes of Schmüdgen (Section 12.5 of {cite}`Schmudgen2012`), von Neumann conjectured that an
operator that is bounded below has a self-adjoint extension with the same lower bound, and proofs
were given by Stone in his book {cite:p}`Stone1932` and by Friedrichs. The other proofs follow
Schmüdgen and Weidmann {cite:p}`Weidmann1980`, except the one for the second derivative on a
half-line, which was written for this page: Schmüdgen obtains the extensions from the general
theory of boundary triplets (Section 14.4 of {cite}`Schmudgen2012`). The theorem on the
four possible spectra is in the book of Conway {cite:p}`Conway1990`. The Cayley transform is also treated by Rudin
{cite:p}`Rudin1991`, and Reed and Simon {cite:p}`ReedSimon1980` explain essential
self-adjointness.

% formalisation-note

Mathlib has the adjoints of partially defined operators and shows that they are closed. The other formalisations are in Tau Ceti, by the Tau Ceti contributors, in the folder `TauCeti/Analysis/InnerProductSpace/LinearPMap`: the double adjoint in `SubmoduleAdjoint.lean`, the maximality of self-adjoint operators in `SelfAdjointMaximal.lean`, the deficiency
subspaces and their invariance in `SelfAdjoint.lean` and `Deficiency.lean`, the four possible spectra in `SymmetricSpectrum.lean`, the Cayley transform of a symmetric operator with $-i$ in its resolvent set in `Cayley/Basic.lean`, the Friedrichs extension in `Friedrichs/Basic.lean`, and the momentum operator on a half-line in `HalfLineMomentum.lean`. The Cayley transform of
other symmetric operators, von Neumann's formula and his classification of the extensions, the criterion with a conjugation, and the operators on an interval and the second derivative on a half-line with their boundary conditions were not found in Mathlib or in Tau Ceti.
