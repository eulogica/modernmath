(sec-one-parameter-operator-groups)=
# One-parameter groups of operators

A strongly continuous group on a Banach space $X$ is a family of bounded operators $U(t)$, $t\in\mathbb{R}$, such that $U(0)=I$, $U(s+t)=U(s)U(t)$, and $U(t)x\to x$ as $t\to0$ for every $x\in X$. On a complex Hilbert space the strongly continuous groups of unitary operators are the families $U(t)=e^{itA}$ for self-adjoint operators $A$, which need not be bounded; this is Stone's theorem. For example, the translations $(U(t)f)(x)=f(x+t)$ on $L^2(\mathbb{R})$ correspond to $A=-i\frac d{dx}$.

This page contains the following.

- The definition of a strongly continuous group and of its generator ({prf:ref}`def-strongly-continuous-group`), and the relation to the two semigroups $U(t)$ and $U(-t)$ for $t\ge0$ ({prf:ref}`prop-strongly-continuous-group-properties`).
- The operators that generate groups ({prf:ref}`thm-generation-of-groups`) and groups of isometries ({prf:ref}`cor-generation-of-isometric-groups`).
- Groups of unitary operators: weak continuity is sufficient ({prf:ref}`prop-weakly-continuous-unitary-groups`), the generators are the skew-adjoint operators ({prf:ref}`thm-skew-adjoint-generators`), and Stone's theorem ({prf:ref}`thm-stone`). The proofs use the Lumer–Phillips theorem and not the spectral theorem.
- Groups of multiplications and of translations ({prf:ref}`ex-multiplication-group` and {prf:ref}`ex-translation-group`).
- The mean ergodic theorem for contraction semigroups on a Hilbert space ({prf:ref}`thm-mean-ergodic-semigroup`).

On this page the scalar field $\mathbb{F}$ is $\mathbb{R}$ or $\mathbb{C}$, $X$ is a Banach space over $\mathbb{F}$, and $H$ is a Hilbert space over $\mathbb{F}$. Inner products are linear in the first variable. Semigroups and their generators are as in {prf:ref}`def-strongly-continuous-semigroup` and {prf:ref}`def-semigroup-generator`. If $A$ is a partially defined operator on $X$, then $-A$ has the domain $D(A)$.

(sec-groups-generators)=
## Groups and their generators

:::{prf:definition} Strongly continuous group
:label: def-strongly-continuous-group

A *strongly continuous group* on $X$ is a family $U=(U(t))_{t\in\mathbb{R}}$ in $B(X)$ with the following properties.

1. $U(0)=I$.
1. $U(s+t)=U(s)U(t)$ for all $s,t\in\mathbb{R}$.
1. $U(t)x\to x$ as $t\to0$ for every $x\in X$.

The *generator* of $U$ is the partially defined operator $A$ on $X$ whose domain $D(A)$ consists of the $x\in X$ for which the limit
$$
Ax=\lim_{t\to0,\,t\ne0}\frac{U(t)x-x}t
$$
exists. A strongly continuous group on a Hilbert space is a *strongly continuous unitary group* if all operators $U(t)$ are unitary.
:::

:::{prf:proposition} Properties of groups
:label: prop-strongly-continuous-group-properties

Let $U$ be a strongly continuous group on $X$ with the generator $A$.

1. Each $U(t)$ is invertible in $B(X)$, and $U(t)^{-1}=U(-t)$. The families $(U(t))_{t\ge0}$ and $(U(-t))_{t\ge0}$ are strongly continuous semigroups with the generators $A$ and $-A$.
1. There are $M\ge1$ and $\omega\ge0$ with $\|U(t)\|\le Me^{\omega|t|}$ for all $t\in\mathbb{R}$, and the map $(t,x)\mapsto U(t)x$ from $\mathbb{R}\times X$ to $X$ is continuous.
1. $A$ is closed and densely defined, and $A$ determines $U$. For $x\in D(A)$ and $t\in\mathbb{R}$ we have $U(t)x\in D(A)$ and $AU(t)x=U(t)Ax$, and the function $t\mapsto U(t)x$ is continuously differentiable on $\mathbb{R}$ with the derivative $t\mapsto U(t)Ax$.
:::

:::{prf:proof}
(1) By the group law $U(t)U(-t)=U(-t)U(t)=I$. Both families satisfy {prf:ref}`def-strongly-continuous-semigroup`. Let $B$ be the generator of $(U(t))_{t\ge0}$. If $x\in D(A)$, then $x\in D(B)$ and $Bx=Ax$. Let $x\in D(B)$. For $t>0$ we have
$$
\frac{U(-t)x-x}{-t}=U(-t)\,\frac{U(t)x-x}t\to Bx\qquad(t\to0),
$$
because $(t,y)\mapsto U(-t)y$ is continuous on $[0,\infty)\times X$ ({prf:ref}`prop-semigroup-orbits-continuous`(2)). So the limit from both sides exists, and $x\in D(A)$. Hence $A=B$. The group $(U(-t))_{t\in\mathbb{R}}$ has the generator $-A$, so the second claim follows from the first one.

(2) The estimate holds for both semigroups with suitable constants ({prf:ref}`prop-semigroup-growth-bound`), and we can take the greater ones. The map is continuous on $[0,\infty)\times X$ and on $(-\infty,0]\times X$ by {prf:ref}`prop-semigroup-orbits-continuous`(2). These two sets are closed and cover $\mathbb{R}\times X$.

(3) By (1) and {prf:ref}`thm-generator-closed-densely-defined` the operator $A$ is closed and densely defined. By {prf:ref}`thm-semigroup-determined-by-generator` the operators $A$ and $-A$ determine the two semigroups. The operators $U(t)$ and $U(h)$ commute. For $x\in D(A)$, $t\in\mathbb{R}$, and $h\ne0$ we have
$$
\frac{U(t+h)x-U(t)x}h=U(t)\,\frac{U(h)x-x}h\to U(t)Ax\qquad(h\to0).
$$
This gives the remaining claims.
:::

:::{prf:theorem} Generation of groups
:label: thm-generation-of-groups

Let $A$ be a partially defined operator on $X$. The following are equivalent:

- (a) $A$ is the generator of a strongly continuous group on $X$;
- (b) $A$ and $-A$ are generators of strongly continuous semigroups on $X$;
- (c) $A$ is densely defined, and there are $M\ge1$ and $\omega\ge0$ such that every real $\lambda$ with $|\lambda|>\omega$ belongs to $\rho(A)$ and $\|R(\lambda,A)^n\|\le M(|\lambda|-\omega)^{-n}$ for all $n\ge1$.

If (b) holds with the semigroups $S_+$ for $A$ and $S_-$ for $-A$, then the group in (a) is given by $U(t)=S_+(t)$ and $U(-t)=S_-(t)$ for $t\ge0$.
:::

:::{prf:proof}
(a)$\Rightarrow$(b) is {prf:ref}`prop-strongly-continuous-group-properties`(1).

(b)$\Leftrightarrow$(c). A number $\lambda$ belongs to $\rho(-A)$ if and only if $-\lambda\in\rho(A)$, and then $R(\lambda,-A)=-R(-\lambda,A)$. So (c) says that $A$ and $-A$ satisfy the condition (b) of {prf:ref}`thm-hille-yosida` with the same $M\ge1$ and $\omega\ge0$. If $A$ and $-A$ are generators, their semigroups have growth bounds with $\omega\ge0$ ({prf:ref}`prop-semigroup-growth-bound`), and we can take the greater constants for both.

(b)$\Rightarrow$(a). Let $x\in D(A)$ and $t>0$. As in the proof of {prf:ref}`thm-semigroup-determined-by-generator`, the function $s\mapsto S_+(s)S_-(s)x$ on $[0,t]$ is differentiable. By {prf:ref}`prop-generator-orbits`(1) we have $S_-(s)x\in D(A)$, and the derivative is
$$
S_+(s)AS_-(s)x+S_+(s)(-A)S_-(s)x=0.
$$
So $S_+(t)S_-(t)x=x$ ({prf:ref}`thm-mean-value-inequality`(2)). Since $D(A)$ is dense, $S_+(t)S_-(t)=I$, and by symmetry $S_-(t)S_+(t)=I$. Hence $S_+(t)$ is invertible with the inverse $S_-(t)$. We define $U$ by the formulas in the theorem.

The operators $S_+(s)$ and $S_-(t)$ commute for all $s,t\ge0$, because $S_-(t)$ is the inverse of $S_+(t)$. If $s$ and $t$ have the same sign, $U(s+t)=U(s)U(t)$ is the semigroup law. For $s\ge t\ge0$ we have $S_+(s)S_-(t)=S_+(s-t)S_+(t)S_-(t)=S_+(s-t)$, and for $t\ge s\ge0$ we have $S_+(s)S_-(t)=S_-(t-s)$ in the same way. So $U$ satisfies the group law. It is strongly continuous because $S_+$ and $S_-$ are, and by {prf:ref}`prop-strongly-continuous-group-properties`(1) its generator is the generator $A$ of $S_+$.
:::

:::{prf:corollary} Groups of isometries
:label: cor-generation-of-isometric-groups

Let $A$ be a densely defined partially defined operator on $X$. The following are equivalent:

- (a) $A$ is the generator of a strongly continuous group $U$ on $X$ such that every $U(t)$ is an isometry;
- (b) $A$ and $-A$ are m-dissipative;
- (c) every real $\lambda\ne0$ belongs to $\rho(A)$, and $\|R(\lambda,A)\|\le1/|\lambda|$.
:::

:::{prf:proof}
If $\|U(t)\|\le1$ for all $t\in\mathbb{R}$, then $\|x\|=\|U(-t)U(t)x\|\le\|U(t)x\|\le\|x\|$, and every $U(t)$ is an isometry. So (a) holds if and only if $A$ and $-A$ generate contraction semigroups ({prf:ref}`prop-strongly-continuous-group-properties`(1) and {prf:ref}`thm-generation-of-groups`). By {prf:ref}`thm-lumer-phillips` this is equivalent to (b). The equivalence of (b) and (c) is {prf:ref}`prop-m-dissipative-resolvent`(2) for $A$ and $-A$, because $R(\lambda,-A)=-R(-\lambda,A)$.
:::

(sec-unitary-groups)=
## Unitary groups

:::{prf:proposition} Weakly continuous unitary groups
:label: prop-weakly-continuous-unitary-groups

Let $U(t)\in B(H)$, $t\in\mathbb{R}$, be unitary operators with $U(s+t)=U(s)U(t)$ for all $s,t\in\mathbb{R}$. If $\langle U(t)x,x\rangle\to\|x\|^2$ as $t\to0$ for every $x\in H$, then $U$ is a strongly continuous unitary group.
:::

:::{prf:proof}
From $U(0)=U(0)U(0)$ we get $U(0)=I$, and
$$
\begin{aligned}
\|U(t)x-x\|^2&=\|U(t)x\|^2-2\operatorname{Re}\langle U(t)x,x\rangle+\|x\|^2\\
&=2\,\|x\|^2-2\operatorname{Re}\langle U(t)x,x\rangle\to0\qquad(t\to0).
\end{aligned}
$$
:::

:::{prf:theorem} Generators of unitary groups
:label: thm-skew-adjoint-generators

Let $A$ be a partially defined operator on $H$. Then $A$ is the generator of a strongly continuous unitary group on $H$ if and only if $A$ is densely defined and $A^*=-A$.
:::

:::{prf:proof}
Let $A$ be the generator of the strongly continuous unitary group $U$. By {prf:ref}`prop-strongly-continuous-group-properties`(3) it is densely defined. The adjoint of $U(t)$ is $U(t)^{-1}=U(-t)$. For $x,y\in D(A)$ we have
$$
\langle Ax,y\rangle=\lim_{t\to0}\Bigl\langle\frac{U(t)x-x}t,y\Bigr\rangle=\lim_{t\to0}\Bigl\langle x,\frac{U(-t)y-y}t\Bigr\rangle=-\langle x,Ay\rangle.
$$
So $-A\subseteq A^*$. Conversely, let $y\in D(A^*)$ and $z=A^*y$. For $x\in D(A)$ and $t\ge0$ we have $U(s)x\in D(A)$ for all $s$, and by {prf:ref}`lem-integrals-continuous-functions`(2)
$$
\begin{aligned}
\langle x,U(-t)y-y\rangle&=\langle U(t)x-x,y\rangle=\int_0^t\langle AU(s)x,y\rangle\,ds\\
&=\int_0^t\langle U(s)x,z\rangle\,ds=\Bigl\langle x,\int_0^tU(-s)z\,ds\Bigr\rangle.
\end{aligned}
$$
Since $D(A)$ is dense, $U(-t)y-y=\int_0^tU(-s)z\,ds$ for all $t\ge0$. By {prf:ref}`prop-generator-orbits`(3) for the semigroup $(U(-t))_{t\ge0}$, whose generator is $-A$, we get $y\in D(A)$ and $-Ay=z$. So $A^*=-A$.

Now let $A$ be densely defined with $A^*=-A$. Then $A=-A^*$ is closed ({prf:ref}`thm-unbounded-adjoint-closed`). For $x\in D(A)$ we have $\langle Ax,x\rangle=\langle x,A^*x\rangle=-\overline{\langle Ax,x\rangle}$, so $\operatorname{Re}\langle Ax,x\rangle=0$. By {prf:ref}`prop-dissipative-functionals`(3) both $A$ and $-A$ are dissipative. Since $A^*=-A$ and $(-A)^*=A$, {prf:ref}`cor-dissipative-adjoint` shows that $A$ and $-A$ generate contraction semigroups. By {prf:ref}`thm-generation-of-groups` the operator $A$ generates a strongly continuous group $U$ with $\|U(t)\|\le1$ for all $t\in\mathbb{R}$. Hence $\|x\|=\|U(-t)U(t)x\|\le\|U(t)x\|\le\|x\|$, and $U(t)$ is a surjective isometry, that is, a unitary operator ({prf:ref}`prop-isometries-unitaries`(4)).
:::

A partially defined operator with $A^*=-A$ is called *skew-adjoint*. For complex Hilbert spaces the skew-adjoint operators are the operators $iA$ with a self-adjoint operator $A$, and the theorem takes the following form.

:::{prf:theorem} Stone's theorem
:label: thm-stone

Let $H$ be a complex Hilbert space.

1. For every self-adjoint partially defined operator $A$ on $H$ there is exactly one strongly continuous unitary group $U$ on $H$ whose generator is $iA$. We write $U(t)=e^{itA}$.
1. Every strongly continuous unitary group $U$ on $H$ is of this form: there is exactly one self-adjoint partially defined operator $A$ on $H$ with $U(t)=e^{itA}$ for all $t\in\mathbb{R}$, namely
   $$
   Ax=-i\lim_{t\to0}\frac{U(t)x-x}t
   $$
      on the space $D(A)$ of the $x\in H$ for which the limit exists.
1. In this situation $D(A)=H$ if and only if $\|U(t)-I\|\to0$ as $t\to0$. In this case $A\in B(H)$ is a bounded self-adjoint operator, and $U(t)$ is the exponential $\exp(itA)$ in $B(H)$.
:::

:::{prf:proof}
Let $A$ be a densely defined partially defined operator on $H$. For $y,z\in H$ we have $\langle iAx,y\rangle=\langle x,z\rangle$ for all $x\in D(A)$ if and only if $\langle Ax,y\rangle=\langle x,iz\rangle$ for all $x\in D(A)$. So $(iA)^*=-iA^*$ with the domain $D(A^*)$. Hence $(iA)^*=-iA$ if and only if $A^*=A$. By {prf:ref}`thm-skew-adjoint-generators` the generators of the strongly continuous unitary groups are therefore the operators $iA$ with a self-adjoint operator $A$. The generator determines the group ({prf:ref}`prop-strongly-continuous-group-properties`(3)). This gives (1) and (2).

(3) By {prf:ref}`prop-strongly-continuous-group-properties`(1) the operators $iA$ and $-iA$ are the generators of the semigroups $(U(t))_{t\ge0}$ and $(U(-t))_{t\ge0}$. So the claims follow from {prf:ref}`prop-bounded-generator` and {prf:ref}`prop-unbounded-adjoint-bounded`(2).
:::

For $x\in D(A)$ the function $u(t)=e^{itA}x$ solves the differential equation $u'=iAu$ with $u(0)=x$ on $\mathbb{R}$ ({prf:ref}`prop-strongly-continuous-group-properties`(3)). With $-A$ in the place of $A$ this is the abstract form of the Schrödinger equation $iu'=Au$.

:::{prf:example} Multiplication groups
:label: ex-multiplication-group

Let $(\Omega,\mu)$ be a measure space, let $m\colon\Omega\to\mathbb{R}$ be measurable, and let $H=L^2(\mu)$ with complex functions. The operators $U(t)f=e^{itm}f$ are unitary, and they form a strongly continuous unitary group: {prf:ref}`ex-multiplication-semigroup` applies to the functions $im$ and $-im$, whose real part is $0$. By {prf:ref}`prop-multiplication-translation-generators`(1) its generator is the multiplication by $im$. So Stone's theorem shows that the multiplication operator
$$
Af=mf,\qquad D(A)=\{f\in L^2(\mu):mf\in L^2(\mu)\},
$$
is self-adjoint, and $e^{itA}$ is the multiplication by $e^{itm}$.

Let $\mathcal{F}$ be the Fourier transform on $L^2(\mathbb{R}^n)$, which is unitary ({prf:ref}`thm-fourier-plancherel`), and let $m\colon\mathbb{R}^n\to\mathbb{R}$ be measurable. The operators $\mathcal{F}^{-1}e^{itm}\mathcal{F}$ form a strongly continuous unitary group, and by {prf:ref}`prop-generator-constructions`(2) its generator is $i\,m(D)$ with $m(D)f=\mathcal{F}^{-1}(m\,\mathcal{F}f)$ on the space of the $f\in L^2(\mathbb{R}^n)$ with $m\,\mathcal{F}f\in L^2(\mathbb{R}^n)$. For $m(\xi)=-|\xi|^2$ we have $m(D)f=\Delta f$ for all $f$ in the Schwartz space $\mathcal{S}$ ({prf:ref}`def-schwartz-space` and {prf:ref}`prop-fourier-schwartz`). We write $\Delta$ for $m(D)$ also on the whole domain. The group $e^{it\Delta}$ solves the free Schrödinger equation $u'=i\Delta u$.
:::

:::{prf:example} Translation group
:label: ex-translation-group

Let $1\le p<\infty$. The operators $(U(t)f)(x)=f(x+t)$, $t\in\mathbb{R}$, form a strongly continuous group of isometries on $L^p(\mathbb{R})$. The strong continuity follows from {prf:ref}`cor-continuity-of-translations`. By {prf:ref}`prop-strongly-continuous-group-properties`(1) and {prf:ref}`prop-multiplication-translation-generators`(2) its generator is the weak derivative $f\mapsto f'$ with the domain $W^{1,p}(\mathbb{R})$. For $p=2$ and complex functions the group is unitary. By Stone's theorem the operator $Af=-if'$ with the domain $W^{1,2}(\mathbb{R})$ is self-adjoint, and $e^{itA}$ is the translation by $t$.
:::

(sec-mean-ergodic-semigroups)=
## The mean ergodic theorem

:::{prf:theorem} Mean ergodic theorem for contraction semigroups
:label: thm-mean-ergodic-semigroup

Let $S$ be a contraction semigroup on $H$ with the generator $A$.

1. Let $P$ be the orthogonal projection of $H$ onto the closed subspace $\{x\in H:S(t)x=x\text{ for all }t\ge0\}=\ker A$. For every $x\in H$
   $$
   \frac1T\int_0^TS(t)x\,dt\to Px\qquad(T\to\infty).
   $$
1. Let $\mathbb{F}=\mathbb{C}$ and $\lambda\in\mathbb{R}$, and let $P_\lambda$ be the orthogonal projection of $H$ onto the closed subspace $\{x\in H:S(t)x=e^{i\lambda t}x\text{ for all }t\ge0\}$. For every $x\in H$
   $$
   \frac1T\int_0^Te^{-i\lambda t}\,S(t)x\,dt\to P_\lambda x\qquad(T\to\infty).
   $$

In particular this holds for $S(t)=U(t)$ with a strongly continuous unitary group $U$ on $H$.
:::

:::{prf:proof}
(1) The two descriptions of the subspace agree by {prf:ref}`prop-generator-eigenvectors`, and the first one shows that it is closed. Let $A_Tx=\frac1T\int_0^TS(t)x\,dt$. The operators $A_T$ satisfy $\|A_T\|\le1$. For $x\in\ker A$ we have $A_Tx=x$. For $x=Az$ with $z\in D(A)$ we have $A_Tx=\frac1T(S(T)z-z)$ by {prf:ref}`prop-generator-orbits`(3), and this converges to $0$ as $T\to\infty$. So $A_Tx\to0$ for all $x$ in the closure of $\operatorname{ran}A$. It remains to show that this closure is the orthogonal complement of $\ker A$, that is, that $(\operatorname{ran}A)^\perp=\ker A$ ({prf:ref}`prop-orthogonal-complement`(2) and (4)).

For $t\ge0$ and $y\in H$ we have
$$
S(t)y=y\qquad\text{if and only if}\qquad S(t)^*y=y.
$$
For if $S(t)^*y=y$, then $\|S(t)y-y\|^2=\|S(t)y\|^2-2\operatorname{Re}\langle y,S(t)^*y\rangle+\|y\|^2\le\|y\|^2-2\,\|y\|^2+\|y\|^2=0$, and the converse follows in the same way, because $\|S(t)^*\|\le1$ and $S(t)^{**}=S(t)$.

Let $y\in(\operatorname{ran}A)^\perp$. For $x\in H$ the vector $S(t)x-x=A\int_0^tS(s)x\,ds$ belongs to $\operatorname{ran}A$ ({prf:ref}`prop-generator-orbits`(2)). So $\langle x,S(t)^*y-y\rangle=\langle S(t)x-x,y\rangle=0$ for all $x\in H$, hence $S(t)^*y=y$ and $S(t)y=y$ for all $t\ge0$, that is, $y\in\ker A$. Conversely, let $y\in\ker A$. Then $S(t)^*y=y$ for all $t\ge0$, and for $z\in D(A)$ we have $\langle Az,y\rangle=\lim_{t\to0}\frac1t\langle S(t)z-z,y\rangle=\lim_{t\to0}\frac1t\langle z,S(t)^*y-y\rangle=0$.

(2) The operators $e^{-i\lambda t}S(t)$ form a contraction semigroup ({prf:ref}`prop-generator-constructions`(1)), and (2) is the statement (1) for it.
:::

{prf:ref}`thm-mean-ergodic-semigroup` says that the average of $S(t)x$ over long times sees only the component of $x$ that does not move. For the powers of one contraction the corresponding result is {prf:ref}`thm-mean-ergodic-hilbert`. For a unitary group $e^{itA}$ the projection $P_\lambda$ is different from $0$ only if $\lambda$ is an eigenvalue of $A$, and it is the projection onto the eigenspace.

% history

Stone announced his theorem in a note and proved it in a paper of 1932 on one-parameter unitary
groups; this is reported by Reed and Simon (Notes to Section VIII.4 of {cite}`ReedSimon1980`).
They also prove a theorem of von Neumann of 1932 by which on a separable space the measurability
of the functions $t\mapsto\langle U(t)x,y\rangle$ is sufficient (Theorem VIII.9 of
{cite}`ReedSimon1980`). Their book and that of Schmüdgen construct $e^{itA}$ by the spectral
theorem for self-adjoint operators (Section VIII.4 of {cite}`ReedSimon1980`; Section 6.1 of
{cite}`Schmudgen2012`). Yosida derived the theorem in 1948 from his representation of contraction
semigroups (Section 4 of {cite}`Yosida1948`), and Schmüdgen gives a second proof, which does not
use the Hille–Yosida theorem, with the generator of the contraction semigroup $(U(t))_{t\ge0}$
(Section 6.4 of {cite}`Schmudgen2012`). The proof on this page also passes to contraction semigroups.
It constructs the group from the operator with the criterion for dissipative operators with a dissipative adjoint, which goes back to Lumer and
Phillips (p. 687 of {cite}`LumerPhillips1961`).

The mean ergodic theorem for one-parameter groups of unitary operators was proved by von Neumann
in 1932 {cite:p}`vonNeumann1932Ergodic`. Riesz and Nagy describe its origin in the study of flows
that preserve a measure and Koopman's idea of 1931 to pass from the flow to unitary operators
(Section 139 of {cite}`RieszNagy1990`). For the powers of one unitary operator they give a proof
that they ascribe to F. Riesz, and they extend it to the powers of a contraction, because a
contraction and its adjoint have the same fixed vectors (Section 144 of {cite}`RieszNagy1990`).
The proof on this page carries this argument over to one-parameter semigroups.

The generators of strongly continuous groups are treated in the lecture notes edited by Nagel
(Sections A-I.1 and A-I.2 of {cite}`ArendtEtAl1986`). For unitary groups the page follows
Schmüdgen (Section 6.1 of {cite}`Schmudgen2012`) and Rudin (Theorem 13.38 of {cite}`Rudin1991`).
In the book of Schmüdgen the letter $A$ in $e^{itA}$ is a self-adjoint operator, so that the generator in the sense of this page is $iA$. Rudin writes $e^{itS}$ with a self-adjoint operator $S$, and his $A$ is the generator itself, so that $A=iS$.

% formalisation-note

Strongly continuous groups, their generators, the construction of a group from two semigroups, Stone's theorem in both directions, and the mean ergodic theorem for unitary groups are formalised in Tau Ceti, in the directory `TauCeti/Analysis/Semigroups/Group` (by the Tau Ceti contributors; the headers of the files `Generator.lean` and `Unitary.lean` also name Jon Crall and Claude Opus 5). The formal proof of Stone's theorem has the same plan as the proof on this page. Groups there act on real normed spaces, and a unitary group on a complex Hilbert space also has a complex generator; the inner product is conjugate linear in the first variable. The groups of Fourier multipliers of {prf:ref}`ex-multiplication-group` are in `TauCeti/Analysis/Fourier/PhaseGroup.lean`. The mean ergodic theorem for semigroups of contractions that are not unitary was not found in Mathlib or in Tau Ceti, and strongly continuous groups were not found in Mathlib.
