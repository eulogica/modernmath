(sec-almost-transitive-spaces-of-continuous-functions)=
# Almost transitive spaces of continuous functions

The norm of a Banach space is almost transitive if the surjective linear isometries carry every unit vector arbitrarily close to every other unit vector. For the space $C_0(L)$ of the continuous functions that vanish at infinity on a locally compact Hausdorff space $L$, this is a condition on the homeomorphisms of $L$ and on the continuous functions of modulus one. With real scalars it never holds if $L$ has more than one point. With complex scalars it holds if $L$ is the pseudo-arc without one of its points, and the spaces $L$ for which it holds resemble this example: none of their compact connected subsets is the union of two smaller ones.

This page contains

1. the definition of transitive and almost transitive norms ({prf:ref}`def-almost-transitive-norm`), and the theorem that the ultrapowers of a space with almost transitive norm have transitive norm ({prf:ref}`prop-ultrapower-transitive`);
2. the description of the surjective isometries between spaces $C_0(L)$ ({prf:ref}`thm-isometries-c0`), and the reduction of almost transitivity to nonnegative functions and to phases ({prf:ref}`prop-almost-positive-transitive`);
3. the theorem that the norm of the real space $C_0(L,\mathbb{R})$ is not almost transitive if $L$ has more than one point ({prf:ref}`thm-real-c0-not-almost-transitive`);
4. necessary conditions on $L$: compact connected subsets are hereditarily indecomposable ({prf:ref}`thm-almost-positive-transitive-indecomposable`), and homeomorphisms move open sets into each other ({prf:ref}`prop-moving-open-sets`);
5. the theorem that the norm of $C_0(P\setminus\{p\},\mathbb{C})$ is almost transitive for the pseudo-arc $P$ and every $p\in P$ ({prf:ref}`thm-punctured-pseudo-arc-almost-transitive`);
6. the theorem that a space $L$ with more than one point for which the norm of $C_0(L)$ is transitive has no $G_\delta$ points, and the existence of such a space $L$ for complex scalars ({prf:ref}`prop-transitive-no-gdelta-points` and {prf:ref}`cor-transitive-commutative-cstar`).

The letter $\mathbb{F}$ stands for $\mathbb{R}$ or $\mathbb{C}$. For a locally compact Hausdorff space $L$ the space $C_0(L,\mathbb{F})$ has the norm $\|f\|=\sup_{s\in L}|f(s)|$ ({prf:ref}`ex-continuous-function-spaces`), and $L^{+}=L\cup\{\infty\}$ is the one-point compactification ({prf:ref}`def-one-point-compactification`), which is a compact Hausdorff space. A function $f\in C_0(L,\mathbb{F})$ is also regarded as the continuous function on $L^{+}$ that extends it and has the value $0$ at $\infty$ ({prf:ref}`prop-vanishing-one-point`). If $\sigma$ is a homeomorphism of $L$ onto itself, its extension to $L^{+}$ with $\sigma(\infty)=\infty$ is a homeomorphism ({prf:ref}`prop-one-point-extension`), and it is denoted by the same letter. A unit vector is a vector of norm one. Compact connected spaces are not assumed to be metrizable, so the word continuum is used only for the metrizable ones ({prf:ref}`def-continuum`).

(sec-transitive-norms)=
## Transitive norms

:::{prf:definition} Transitive and almost transitive norms
:label: def-almost-transitive-norm

The norm of a normed space $X$ is *transitive* if for any two unit vectors $x,y\in X$ there is a surjective linear isometry $T\colon X\to X$ with $Tx=y$. It is *almost transitive* if for any two unit vectors $x,y\in X$ and every $\varepsilon>0$ there is a surjective linear isometry $T\colon X\to X$ with $\|Tx-y\|<\varepsilon$.
:::

In other words, the group of the surjective linear isometries of $X$ acts on the unit sphere with a single orbit in the first case, and with dense orbits in the second case.

:::{prf:example} Hilbert spaces
:label: ex-hilbert-space-transitive

The norm of every real or complex Hilbert space $H$ is transitive.
:::

:::{prf:proof}
Let $x$ and $y$ be unit vectors. If $y=\lambda x$ for a scalar $\lambda$, then $|\lambda|=1$, and multiplication by $\lambda$ is the required map. Otherwise let $E$ be the span of $x$ and $y$, and choose orthonormal bases $(x,x')$ and $(y,y')$ of $E$. The linear map that sends $x$ to $y$ and $x'$ to $y'$ and is the identity on the orthogonal complement of $E$ is a surjective isometry.
:::

An almost transitive norm becomes transitive if one passes to an ultrapower. The separable subspaces of a space with almost transitive norm can be enlarged to separable subspaces of the same kind.

:::{prf:proposition} Ultrapowers
:label: prop-ultrapower-transitive

Let $X$ be a Banach space with almost transitive norm and $\omega$ an ultrafilter on $\mathbb{N}$ that is not principal. Let $\ell^\infty(X)$ be the Banach space of the bounded sequences in $X$ with the supremum norm, let $c_\omega(X)$ be the subspace of the sequences $(x_n)$ with $\lim_\omega\|x_n\|=0$, and let $X^\omega=\ell^\infty(X)/c_\omega(X)$.

1. The subspace $c_\omega(X)$ is closed, so $X^\omega$ is a Banach space. The class $[(x_n)]$ of a sequence has the norm $\lim_\omega\|x_n\|$, and the constant sequences give a linear isometry of $X$ into $X^\omega$.
2. The norm of $X^\omega$ is transitive.
3. If $X$ is a C*-algebra, then $X^\omega$ is its norm ultrapower, a C*-algebra, and it is commutative if $X$ is commutative.
:::

:::{prf:proof}
(1) Let $x=(x_n)$ be a bounded sequence and $c=\lim_\omega\|x_n\|$. For $z\in c_\omega(X)$ we have $\|x-z\|\geq\|x_n\|-\|z_n\|$ for all $n$, so $\|x-z\|\geq c$. In particular, a sequence in the closure of $c_\omega(X)$ belongs to $c_\omega(X)$. For $\varepsilon>0$ let $z_n=0$ if $\|x_n\|\leq c+\varepsilon$ and $z_n=x_n$ otherwise. Then $(z_n)\in c_\omega(X)$ and $\|x-z\|\leq c+\varepsilon$. So the norm of the class is $c$.

(2) Let $\xi=[(x_n)]$ and $\eta=[(y_n)]$ be unit vectors. Put $x_n'=x_n/\|x_n\|$ if $x_n\neq0$, and let $x_n'$ be any unit vector if $x_n=0$. Since $\lim_\omega\|x_n\|=1$, the set of the $n$ with $x_n\neq0$ belongs to $\omega$, and for these $n$ we have $\|x_n-x_n'\|=|\|x_n\|-1|$. So $\xi=[(x_n')]$, and we may assume that all $x_n$ and, in the same way, all $y_n$ are unit vectors. Choose surjective linear isometries $T_n$ of $X$ with $\|T_nx_n-y_n\|<1/n$ for $n\geq1$. The map $[(u_n)]\mapsto[(T_nu_n)]$ is a well defined linear isometry of $X^\omega$, and the isometries $T_n^{-1}$ give its inverse. It maps $\xi$ to $\eta$, because a sequence that converges to $0$ has limit $0$ along $\omega$.

(3) This is the construction in {prf:ref}`def-sequence-algebra`. Quotients of commutative algebras are commutative.
:::

:::{prf:proposition} Separable subspaces
:label: prop-separable-almost-transitive-subspaces

Let $X$ be a Banach space with almost transitive norm and $S\subseteq X$ a separable subset. There is a separable closed subspace $Y$ of $X$ that contains $S$ and has almost transitive norm. If $X$ is a C*-algebra, one can choose for $Y$ a C*-subalgebra of $X$.
:::

:::{prf:proof}
Let $Q$ be $\mathbb{Q}$ or $\mathbb{Q}+i\mathbb{Q}$, for real or complex scalars. We call a countable subset of $X$ admissible if it is a linear space over $Q$ and, when $X$ is a C*-algebra, closed under products and adjoints. Every countable subset of $X$ is contained in a smallest admissible set. Let $D_0$ be an admissible set that contains a countable dense subset of $S$, and let $G_0$ be the trivial group. If the admissible set $D_k$ and the countable group $G_k$ of surjective linear isometries of $X$ are defined, choose for all nonzero $x,y\in D_k$ and $m\geq1$ a surjective linear isometry $T$ of $X$ with $\|T(x/\|x\|)-y/\|y\|\|<1/m$. Let $G_{k+1}$ be the group generated by $G_k$ and these countably many isometries, and let $D_{k+1}$ be an admissible set that contains $Tx$ for all $T\in G_{k+1}$ and $x\in D_k$.

Let $D=\bigcup_kD_k$, $G=\bigcup_kG_k$, and $Y=\overline{D}$. Then $Y$ is a separable closed subspace, and a C*-subalgebra if $X$ is a C*-algebra, and it contains $S$. Let $T\in G_k$ and $x\in D_j$. For $l=\max\{k,j\}$ we have $T\in G_{l+1}$ and $x\in D_l$, so $Tx\in D_{l+1}$. Hence $TD\subseteq D$ for every $T\in G$, and the same holds for $T^{-1}$. So every $T\in G$ restricts to a surjective linear isometry of $Y$. The vectors $x/\|x\|$ with $x\in D\setminus\{0\}$ are dense in the unit sphere of $Y$, and any two of them are moved arbitrarily close to each other by elements of $G$. So the norm of $Y$ is almost transitive.
:::

(sec-isometries-c0)=
## Isometries of spaces of continuous functions

:::{prf:theorem} Banach–Stone theorem for functions that vanish at infinity
:label: thm-isometries-c0

Let $L$ and $M$ be nonempty locally compact Hausdorff spaces. If $\sigma\colon M\to L$ is a homeomorphism and $\omega\colon M\to\mathbb{F}$ is a continuous function with $|\omega(m)|=1$ for all $m\in M$, then

$$
(Tf)(m)=\omega(m)f(\sigma(m))\qquad(f\in C_0(L,\mathbb{F}),\ m\in M)
$$

defines a surjective linear isometry $T\colon C_0(L,\mathbb{F})\to C_0(M,\mathbb{F})$. Every surjective linear isometry from $C_0(L,\mathbb{F})$ to $C_0(M,\mathbb{F})$ has this form, and it determines $\sigma$ and $\omega$.
:::

:::{prf:proof}
The first claim is clear. The inverse of $T$ is $g\mapsto(\overline{\omega}\,g)\circ\sigma^{-1}$.

*Extreme points.* Let $X=C_0(L,\mathbb{F})$, and let $B$ be the closed unit ball of $X^*$. For $s\in L$ let $\delta_s\in X^*$ be the evaluation $f\mapsto f(s)$, and let $\delta_\infty=0$. We show that the extreme points of $B$ are the functionals $\lambda\delta_s$ with $s\in L$ and $|\lambda|=1$.

The set $E=\{\lambda\delta_s:|\lambda|=1,\ s\in L^{+}\}$ is the image of the product of two compact spaces under a map that is continuous for the weak* topology, because every $f\in X$ is continuous on $L^{+}$. So $E$ is weak* compact. Let $C$ be its weak* closed convex hull. If there were $\varphi\in B\setminus C$, a weak* continuous functional would separate $\varphi$ from $C$ ({prf:ref}`thm-separation`). Such a functional is the evaluation at some $f\in X$ ({prf:ref}`prop-weak-continuous-functionals`), so

$$
\operatorname{Re}\varphi(f)>\sup\{\operatorname{Re}\lambda f(s):|\lambda|=1,\ s\in L\}=\|f\|,
$$

which contradicts $\|\varphi\|\leq1$. So $C=B$, and by {prf:ref}`thm-milman` every extreme point of $B$ belongs to $E$. The functional $0$ is not an extreme point of $B$, because $X\neq\{0\}$.

Conversely let $s\in L$ and $\delta_s=t\mu+(1-t)\nu$ with $\mu,\nu\in B$ and $0<t<1$. Let $f\in X$ vanish on an open neighbourhood $U$ of $s$, and let $\|f\|\leq1$. By {prf:ref}`thm-urysohn-locally-compact` there is a continuous function $u\colon L\to[0,1]$ with compact support contained in $U$ and $u(s)=1$. Since $|\mu(u)|\leq1$, $|\nu(u)|\leq1$, and $t\mu(u)+(1-t)\nu(u)=1$, we have $\mu(u)=\nu(u)=1$. For every scalar $\zeta$ with $|\zeta|=1$ we have $\|u+\zeta f\|\leq1$, and so $|1+\zeta\mu(f)|\leq1$. With $\zeta\mu(f)=|\mu(f)|$ this gives $\mu(f)=0$. Now let $f\in X$ be any function with $f(s)=0$, and let $\varepsilon>0$. The set $K=\{|f|\geq\varepsilon\}$ is compact and does not contain $s$, so there is a continuous function $k\colon L\to[0,1]$ with compact support that is $1$ on $K$ and such that $s\notin\operatorname{supp}(k)$. The function $kf$ vanishes in a neighbourhood of $s$, and $\|f-kf\|\leq\varepsilon$. So $\mu(f)=0$. Hence the kernel of $\delta_s$ is contained in the kernel of $\mu$, and $\mu=c\delta_s$ for a scalar $c$. Evaluation at a function $u$ as above gives $c=1$. So $\mu=\delta_s$, and then $\nu=\delta_s$. Hence $\delta_s$ is an extreme point, and so is $\lambda\delta_s$ for $|\lambda|=1$.

*Isometries.* Let $T\colon C_0(L,\mathbb{F})\to C_0(M,\mathbb{F})$ be a surjective linear isometry. Its adjoint $T^*$ is a linear isometry of the dual spaces that is bijective, so it maps the extreme points of the unit ball onto the extreme points. Hence for every $m\in M$ there are $\omega(m)\in\mathbb{F}$ with $|\omega(m)|=1$ and $\sigma(m)\in L$ with $T^*\delta_m=\omega(m)\delta_{\sigma(m)}$, that is, $(Tf)(m)=\omega(m)f(\sigma(m))$ for all $f\in C_0(L,\mathbb{F})$. They are unique. Indeed if $\lambda\delta_s=\lambda'\delta_{s'}$ with $|\lambda|=|\lambda'|=1$, then $s=s'$, because there is a function in $C_0(L,\mathbb{F})$ with the value $1$ at $s$ and $0$ at $s'$ if $s\neq s'$, and then $\lambda=\lambda'$.

Let $m_0\in M$, and let $V\subseteq L$ be an open neighbourhood of $\sigma(m_0)$. Choose a compact neighbourhood $W\subseteq V$ of $\sigma(m_0)$ and a continuous function $f\colon L\to[0,1]$ with compact support contained in $V$ that is $1$ on $W$. The set $\{m:(Tf)(m)\neq0\}$ is an open neighbourhood of $m_0$, and $\sigma$ maps it into $V$. So $\sigma$ is continuous. On the neighbourhood $\sigma^{-1}(W)$ of $m_0$ we have $\omega=Tf$, so $\omega$ is continuous. The same applies to $T^{-1}$ and gives a continuous map $\tau\colon L\to M$ and a continuous function $\vartheta\colon L\to\mathbb{F}$ of modulus one with $(T^{-1}g)(s)=\vartheta(s)g(\tau(s))$. From $T^{-1}T=1$ we obtain $f(s)=\vartheta(s)\,\omega(\tau(s))\,f(\sigma(\tau(s)))$ for all $f$ and $s$. By the uniqueness, $\sigma(\tau(s))=s$ for all $s\in L$. In the same way $\tau(\sigma(m))=m$ for all $m\in M$. So $\sigma$ is a homeomorphism.
:::

For $L=M$ this describes the group of the surjective linear isometries of $C_0(L,\mathbb{F})$. Almost transitivity can now be split into two conditions. The first one concerns only the homeomorphisms of $L$, and the second one only functions of modulus one.

:::{prf:definition} Almost positive transitivity and almost polar decompositions
:label: def-almost-positive-transitive

Let $L$ be a nonempty locally compact Hausdorff space.

1. The space $C_0(L,\mathbb{F})$ is *almost positive transitive* if for any two unit vectors $f,g\in C_0(L,\mathbb{F})$ with $f\geq0$ and $g\geq0$ and every $\varepsilon>0$ there is a surjective linear isometry $T$ of $C_0(L,\mathbb{F})$ with $\|Tg-f\|<\varepsilon$.
2. The space $C_0(L,\mathbb{F})$ has *almost polar decompositions* if for every $f\in C_0(L,\mathbb{F})$ and every $\varepsilon>0$ there is a surjective linear isometry $T$ of $C_0(L,\mathbb{F})$ with $\|T|f|-f\|<\varepsilon$.
:::

:::{prf:proposition} Nonnegative functions and phases
:label: prop-almost-positive-transitive

Let $L$ be a nonempty locally compact Hausdorff space.

1. The space $C_0(L,\mathbb{F})$ is almost positive transitive if and only if for any two continuous functions $f,g\colon L\to[0,1]$ that vanish at infinity and have norm one, and for every $\varepsilon>0$, there is a homeomorphism $\sigma$ of $L$ onto itself with $\|f-g\circ\sigma\|<\varepsilon$. So $C_0(L,\mathbb{R})$ is almost positive transitive if and only if $C_0(L,\mathbb{C})$ is.
2. The space $C_0(L,\mathbb{F})$ has almost polar decompositions if and only if for every $f\in C_0(L,\mathbb{F})$ and every $\varepsilon>0$ there is a continuous function $\omega\colon L\to\mathbb{F}$ with $|\omega|=1$ and $\|\omega|f|-f\|<\varepsilon$.
3. The norm of $C_0(L,\mathbb{F})$ is almost transitive if and only if $C_0(L,\mathbb{F})$ is almost positive transitive and has almost polar decompositions.
:::

:::{prf:proof}
By {prf:ref}`thm-isometries-c0` every surjective linear isometry $T$ of $C_0(L,\mathbb{F})$ has the form $Tg=\omega\cdot(g\circ\sigma)$ with $|\omega|=1$, and every such formula gives one.

(1) Let $f,g\geq0$. Then $|f-g\circ\sigma|=\bigl||f|-|\omega\cdot(g\circ\sigma)|\bigr|\leq|f-Tg|$ at every point, so $\|f-g\circ\sigma\|\leq\|f-Tg\|$. Conversely $g\mapsto g\circ\sigma$ is a surjective linear isometry.

(2) Multiplication by $\omega$ is a surjective linear isometry, so the condition is sufficient. Let $\|T|f|-f\|<\varepsilon/2$ with $T$ given by $\omega$ and $\sigma$. At every point $\bigl||f|\circ\sigma-|f|\bigr|\leq|\omega\cdot(|f|\circ\sigma)-f|$, and therefore

$$
\|\omega|f|-f\|\leq\|\omega\cdot(|f|-|f|\circ\sigma)\|+\|\omega\cdot(|f|\circ\sigma)-f\|<\varepsilon.
$$

(3) If the norm is almost transitive, both conditions hold, since $\||f|\|=\|f\|$. Conversely let $f$ and $g$ be unit vectors and $\varepsilon>0$. There are surjective linear isometries $T_1$, $T_2$, and $S$ with $\|T_1|f|-f\|<\varepsilon/3$, $\|T_2|g|-g\|<\varepsilon/3$, and $\|S|f|-|g|\|<\varepsilon/3$. Let $T=T_2ST_1^{-1}$. Then

$$
\|Tf-g\|\leq\|f-T_1|f|\|+\|S|f|-|g|\|+\|T_2|g|-g\|<\varepsilon.
$$
:::

(sec-real-c0)=
## Compact open sets and real scalars

:::{prf:proposition} Compact open sets
:label: prop-no-compact-open-sets

Let $L$ be a locally compact Hausdorff space with at least two points such that $C_0(L,\mathbb{F})$ is almost positive transitive. No nonempty subset of $L$ is both compact and open. In particular $L$ is not compact, and $L^{+}$ is connected.
:::

:::{prf:proof}
Let $U\subseteq L$ be nonempty, compact, and open. The characteristic function $g$ of $U$ is a unit vector in $C_0(L,\mathbb{F})$. Let $x$ and $y$ be distinct points of $L$. They have disjoint open neighbourhoods, so by {prf:ref}`thm-urysohn-locally-compact` there are continuous functions $u,v\colon L\to[0,1]$ with disjoint compact supports such that $u(x)=1$ and $v(y)=1$. The function $f=u+\frac12v$ is a unit vector with $f(y)=\frac12$. For every homeomorphism $\sigma$ of $L$ the function $g\circ\sigma$ has only the values $0$ and $1$, so $\|f-g\circ\sigma\|\geq\frac12$. This contradicts {prf:ref}`prop-almost-positive-transitive`(1).

If $L$ were compact, $U=L$ would be such a set. If $L^{+}$ were the union of two disjoint nonempty closed sets, the one that does not contain $\infty$ would be a nonempty compact open subset of $L$.
:::

For a compact Hausdorff space $K$ with more than one point it follows that the norm of $C(K)$ is not almost transitive, for both fields of scalars.

:::{prf:theorem} Real scalars
:label: thm-real-c0-not-almost-transitive

Let $L$ be a locally compact Hausdorff space with at least two points. The norm of $C_0(L,\mathbb{R})$ is not almost transitive.
:::

:::{prf:proof}
Suppose that it is almost transitive, and let $C\subseteq L$ be a connected set that contains two distinct points $x$ and $y$. There are continuous functions $u,v\colon L\to[0,1]$ with disjoint compact supports such that $u(x)=1$ and $v(y)=1$. Let $f=u-v$ and $g=u+v$, which are unit vectors. By {prf:ref}`thm-isometries-c0` every surjective linear isometry $T$ has the form $Tg=\omega\cdot(g\circ\sigma)$, where $\omega\colon L\to\{1,-1\}$ is continuous. So $\omega$ is constant on $C$. Since $g\geq0$, the function $Tg$ is nonnegative on $C$ or nonpositive on $C$. But $f(x)=1$ and $f(y)=-1$, so $\|Tg-f\|\geq1$, a contradiction.

Hence $L$ is totally disconnected. By {prf:ref}`thm-locally-compact-totally-disconnected` its topology has a base of sets that are open and closed. A point $x$ of $L$ has a compact neighbourhood $W$, and the interior of $W$ contains an open and closed set $U$ with $x\in U$. Then $U$ is compact and open. By {prf:ref}`prop-almost-positive-transitive`(3) the space $C_0(L,\mathbb{R})$ is almost positive transitive, so this contradicts {prf:ref}`prop-no-compact-open-sets`.
:::

(sec-closed-sublevel-sets)=
## Functions with a prescribed sublevel set

:::{prf:lemma} Interior of a proper connected subset
:label: lem-interior-of-proper-subcontinuum

Let $K$ be a compact connected Hausdorff space, $D\subseteq K$ a compact connected subset with $D\neq K$ whose interior in $K$ is not empty, and $x\in K\setminus D$. There is a compact connected set $C\subseteq K$ with $C\neq K$ whose interior in $K$ contains $x$.
:::

:::{prf:proof}
The set $W=K\setminus D$ is open and contains $x$. If $W$ is connected, let $C=\overline{W}$. It is connected, its interior contains $W$, and it does not meet the interior of $D$, so $C\neq K$.

If $W$ is not connected, it is the union of two disjoint nonempty sets $U$ and $V$ that are open in $W$, and hence in $K$, with $x\in U$. Let $C=D\cup U=K\setminus V$. This set is compact and not equal to $K$, and its interior contains $U$. Suppose that $C$ is the union of two disjoint nonempty closed sets $E_1$ and $E_2$. The connected set $D$ is contained in one of them, say in $E_2$. Then $E_1\subseteq U$, and $E_1=U\setminus E_2$ is open in $K$. It is also closed in $K$ and not empty, and it is not equal to $K$ since $D\neq\emptyset$. This contradicts the connectedness of $K$. So $C$ is connected.
:::

:::{prf:lemma} Prescribing a closed sublevel set
:label: lem-closed-sublevel-set

Let $(T,d)$ be a metric space, $F\subseteq T$ a closed set with $F\neq T$ and with nonempty interior, $A$ a nonempty subset of the interior of $F$, $B$ a nonempty subset of $T\setminus F$, and $0<\eta<1$. There is a continuous function $f\colon T\to[0,1]$ with

$$
f|_A=0,\qquad f^{-1}([0,\eta])=F,\qquad f|_B=1
$$

if and only if the closure of $A$ is contained in the interior of $F$ and the closure of $B$ is disjoint from $F$. In particular there is such a function if the distance from $A$ to $T\setminus F$ and the distance from $B$ to $F$ are both positive.
:::

:::{prf:proof}
If $f$ is such a function, the open set $f^{-1}([0,\eta))$ is contained in the interior of $F$, and it contains the closure of $A$, on which $f=0$. On the closure of $B$ we have $f=1$, so it is disjoint from $F$.

Conversely let $E$ be the complement of the interior of $F$, and for $t\in T$ let

$$
u(t)=\frac{d(t,A)}{d(t,A)+d(t,E)},\qquad v(t)=\frac{d(t,F)}{d(t,F)+d(t,B)}.
$$

The closed sets $\overline{A}$ and $E$ are disjoint, and so are $F$ and $\overline{B}$. So the denominators are positive, and $u$ and $v$ are continuous functions with values in $[0,1]$. On $A$ we have $u=0$, on $B$ we have $v=1$, on $F$ we have $v=0$, and on $T\setminus F$ we have $u=1$ and $v>0$. So $f=\eta u+(1-\eta)v$ has the required properties.

If the two distances are positive, the closure of $A$ does not meet $E=\overline{T\setminus F}$, and the closure of $B$ does not meet $F$.
:::

It does not suffice that $B$ has positive distance from the interior of $F$.

:::{prf:example} Distance from the interior
:label: ex-closed-sublevel-set

Let $T=\mathbb{R}$, $F=[0,1]\cup\{3\}$, $A=\{\frac12\}$, and $B=\{3+\frac1n:n\geq1\}$. The distance from $A$ to $T\setminus F$ is $\frac12$, and the distance from $B$ to the interior of $F$ is $2$. But for no $\eta\in(0,1)$ is there a continuous function $f\colon\mathbb{R}\to[0,1]$ with $f|_A=0$, $f^{-1}([0,\eta])=F$, and $f|_B=1$.
:::

:::{prf:proof}
The interior of $F$ is $(0,1)$, which gives the two distances. If $f|_B=1$, then $f(3)=\lim_nf(3+\frac1n)=1$ by continuity. But $3\in F$ requires $f(3)\leq\eta$.
:::

(sec-almost-positive-transitive-subcontinua)=
## Compact connected subsets

:::{prf:theorem} Hereditary indecomposability
:label: thm-almost-positive-transitive-indecomposable

Let $L$ be a locally compact Hausdorff space with at least two points such that $C_0(L,\mathbb{F})$ is almost positive transitive.

1. Let $K\subseteq L^{+}$ be compact and connected, and let $C\subseteq K$ be compact and connected with $C\neq K$. If $\infty$ does not belong to the frontier of $C$ relative to $K$, then the interior of $C$ relative to $K$ is empty.
2. If $C$ and $D$ are compact connected subsets of $L$ with a common point, then $C\subseteq D$ or $D\subseteq C$. So no compact connected subset of $L$ is the union of two compact connected sets that are both different from it, and every subcontinuum of $L$ is hereditarily indecomposable.
:::

:::{prf:proof}
By {prf:ref}`prop-no-compact-open-sets` the space $L$ is not compact. The space $L^{+}$ is normal, so Urysohn's lemma applies to it.

(1) Suppose that the interior of $C$ relative to $K$, which we denote by $C'$, is not empty. The frontier of $C$ relative to $K$ is $C\setminus C'$. If $\infty\in K\setminus C$, {prf:ref}`lem-interior-of-proper-subcontinuum` gives a compact connected set $D\subseteq K$ with $D\neq K$ whose interior relative to $K$ contains $\infty$. We replace $C$ by $D$. So we may assume that $\infty\notin K$ or $\infty\in C'$.

Choose $a\in C'$ and $b\in K\setminus C$. The point $b$ is not $\infty$. The closed sets $\{a,\infty\}$ and $K\setminus C'$ are disjoint, and so are the closed sets $C\cup\{\infty\}$ and $\{b\}$. So there are continuous functions $u,v\colon L^{+}\to[0,1]$ with

$$
u(a)=u(\infty)=0,\quad u|_{K\setminus C'}=1,\quad v|_{C\cup\{\infty\}}=0,\quad v(b)=1.
$$

Let $f=\frac35u+\frac25v$. Then $f(\infty)=f(a)=0$, $f(b)=1$, $f\leq\frac35$ on $C$, and $f\geq\frac35$ on $K\setminus C$. As $K$ is connected, $f(K)=[0,1]$.

Let $G\colon[0,1]\to[0,1]$ be the function with $G(0)=0$, $G(\frac13)=\frac45$, $G(\frac12)=\frac25$, and $G(1)=1$ that is affine between these points. Then $G\leq\frac45$ on $[0,\frac12]$ and $G\geq\frac25$ on $[\frac13,1]$. Choose a continuous function $r_0\colon L^{+}\to[0,1]$ with $r_0(\infty)=0$ and $r_0(b)=1$, and let $g=G\circ r_0$. Then $g(\infty)=0$ and $g(b)=1$. So $f$ and $g$ restrict to nonnegative unit vectors in $C_0(L,\mathbb{F})$. By {prf:ref}`prop-almost-positive-transitive`(1) there is a homeomorphism $\sigma$ of $L$ such that, for $r=r_0\circ\sigma$,

$$
|f(t)-G(r(t))|<\tfrac15\qquad\text{for all }t\in L^{+}.
$$

Choose $t_1,t_2\in K$ with $f(t_1)=1$ and $f(t_2)=\frac15$. Then $G(r(t_1))>\frac45$, so $r(t_1)>\frac12$, and $G(r(t_2))<\frac25$, so $r(t_2)<\frac13$. As $r(K)$ is connected, there is $t_3\in K$ with $r(t_3)=\frac12$, and $f(t_3)<\frac25+\frac15=\frac35$. Both $t_2$ and $t_3$ belong to $C$, because $f\geq\frac35$ on $K\setminus C$. As $r(C)$ is connected, there is $t_4\in C$ with $r(t_4)=\frac13$. Then $f(t_4)>\frac45-\frac15=\frac35$, although $f\leq\frac35$ on $C$. This is a contradiction.

(2) The set $K=C\cup D$ is compact and connected, and $\infty\notin K$. If neither $C\subseteq D$ nor $D\subseteq C$, then $C\neq K$ and $D\neq K$. The set $K\setminus D$ is nonempty and open in $K$, and it is contained in $C$. So the interior of $C$ relative to $K$ is not empty, which contradicts (1). If a compact connected set is the union of two nonempty compact connected sets, these have a common point, so one of them contains the other and is the whole set. The last claim is {prf:ref}`prop-hereditarily-indecomposable`(1).
:::

(sec-moving-open-sets)=
## Moving open sets

:::{prf:proposition} Moving open sets
:label: prop-moving-open-sets

Let $L$ be a nonempty locally compact Hausdorff space.

1. Let $C_0(L,\mathbb{F})$ be almost positive transitive. Let $G_1$ and $G_2$ be nonempty open subsets of $L$ such that the closure of $G_1$ in $L$ is compact, and let $H\subseteq G_2$ be a set whose closure in $L$ is compact and contained in $G_2$. There is a homeomorphism $\sigma$ of $L$ onto itself with

   $$
   H\subseteq\sigma(G_1)\subseteq G_2.
   $$
2. The conditions on $G_1$ in (1) are necessary in the following sense. If $G_1=\emptyset$ and $H\neq\emptyset$, no homeomorphism $\sigma$ satisfies $H\subseteq\sigma(G_1)$. If the closure of $G_1$ in $L$ is not compact and the closure of $G_2$ in $L$ is compact, no homeomorphism $\sigma$ satisfies $\sigma(G_1)\subseteq G_2$.
:::

:::{prf:proof}
(1) The closures of $G_1$ and $H$ in $L$ are compact, so they are also the closures in $L^{+}$. Choose $a\in G_1$ and $b\in G_2$. By Urysohn's lemma there are continuous functions $u,v,g\colon L^{+}\to[0,1]$ with

$$
u(\infty)=0,\quad u|_{\overline{G_1}}=1,\quad v(a)=1,\quad v|_{L^{+}\setminus G_1}=0,\quad g|_{\overline{H}\cup\{b\}}=1,\quad g|_{L^{+}\setminus G_2}=0.
$$

Let $f=\frac12(u+v)$. The functions $f$ and $g$ vanish at $\infty$ and have norm one, and $f\geq\frac12$ on $G_1$ and $f\leq\frac12$ on $L\setminus G_1$. By {prf:ref}`prop-almost-positive-transitive`(1) there is a homeomorphism $\sigma$ of $L$ with $\|f-g\circ\sigma\|<\frac13$. For $t\in G_1$ we have $g(\sigma(t))>\frac16$, so $\sigma(t)\in G_2$. For $y\in H$ we have $f(\sigma^{-1}(y))>\frac23$, so $\sigma^{-1}(y)\in G_1$.

(2) The first claim is clear. If $\sigma(G_1)\subseteq G_2$ and $\overline{G_2}$ is compact, then $\overline{G_1}$ is a closed subset of the compact set $\sigma^{-1}(\overline{G_2})$, so it is compact.
:::

:::{prf:corollary} Dense orbits
:label: cor-dense-homeomorphism-orbits

Let $L$ be a nonempty locally compact Hausdorff space such that $C_0(L,\mathbb{F})$ is almost positive transitive. For every $x\in L$ the points $\sigma(x)$, where $\sigma$ runs through the homeomorphisms of $L$ onto itself, form a dense subset of $L$.
:::

:::{prf:proof}
Let $G_2\subseteq L$ be open and not empty, and let $G_1$ be an open neighbourhood of $x$ with compact closure. {prf:ref}`prop-moving-open-sets`(1) with $H=\emptyset$ gives a homeomorphism $\sigma$ with $\sigma(x)\in G_2$.
:::

(sec-extension-of-phases)=
## Extension of phases

We turn to almost polar decompositions for complex scalars. A complex function $f$ has a phase $f/|f|$ only where it does not vanish, and the phase has to be extended to the whole space. This is possible if the covering dimension of the space is at most one. The next lemma states this condition in terms of covers.

:::{prf:lemma} Extension of maps to the circle
:label: lem-circle-extension-covering-dimension-one

Let $Y$ be a normal space such that every finite open cover of $Y$ has a finite open refinement with the property that no point of $Y$ belongs to three different members of it. Let $A\subseteq Y$ be closed. Every continuous map from $A$ to the circle $\{z\in\mathbb{C}:|z|=1\}$ extends to a continuous map from $Y$ to the circle.
:::

:::{prf:proof}
Let $s$ be a continuous map from $A$ to the circle. By {prf:ref}`thm-tietze-extension`, applied to the real and the imaginary part, there is a bounded continuous function $w\colon Y\to\mathbb{C}$ that extends $s$. Its range is covered by finitely many open discs of diameter less than $\frac18$. The preimages of these discs form a finite open cover of $Y$. Let $U_1,\dots,U_m$ be a finite open refinement of this cover by nonempty sets such that no point belongs to three of them, and let $(\lambda_i)_{i\leq m}$ be a partition of unity on $Y$ with $\operatorname{supp}(\lambda_i)\subseteq U_i$ for all $i$ ({prf:ref}`thm-partition-of-unity-normal`).

For every $i$ choose $t_i\in U_i$. Choose one after the other numbers $z_1,\dots,z_m\in\mathbb{C}\setminus\{0\}$ with $|z_i-w(t_i)|<\frac18$ such that $z_i$ does not lie on any of the real lines through $0$ and $z_j$ for $j<i$. Let $v=\sum_i\lambda_iz_i$. At every $y\in Y$ at most two of the numbers $\lambda_i(y)$ are not zero. So $v(y)$ is one of the points $z_i$, or it lies on the segment between two of them, and this segment does not contain $0$. Hence $v$ has no zero. If $\lambda_i(y)\neq0$, then $y\in U_i$ and $|z_i-w(y)|\leq|z_i-w(t_i)|+|w(t_i)-w(y)|<\frac14$. So $|v(y)-w(y)|<\frac14$ for every $y\in Y$.

Let $\theta\colon[0,\infty)\to[0,1]$ be a continuous function that is $0$ on $[0,\frac12]$ and $1$ on $[\frac34,\infty)$, and let

$$
W=(1-\theta(|w|))\,v+\theta(|w|)\,w .
$$

If $|w(y)|\leq\frac12$, then $W(y)=v(y)\neq0$. If $|w(y)|>\frac12$, then $|W(y)-w(y)|\leq|v(y)-w(y)|<\frac14$, and so $W(y)\neq0$. On $A$ we have $|w|=1$, so $W=w=s$. Hence $W/|W|$ is the required extension.
:::

:::{prf:proposition} Almost polar decompositions
:label: prop-almost-polar-decompositions

Let $L$ be a nonempty locally compact Hausdorff space such that every finite open cover of $L^{+}$ has a finite open refinement with the property that no point of $L^{+}$ belongs to three different members of it. Then $C_0(L,\mathbb{C})$ has almost polar decompositions. In particular this is true if $L^{+}$ is a chainable continuum.
:::

:::{prf:proof}
Let $f\in C_0(L,\mathbb{C})$ and $\varepsilon>0$. The set $A=\{t\in L^{+}:|f(t)|\geq\varepsilon/4\}$ is closed. The space $L^{+}$ is compact and Hausdorff, and hence normal, so by {prf:ref}`lem-circle-extension-covering-dimension-one` the map $f/|f|$ on $A$ extends to a continuous function $\omega\colon L^{+}\to\mathbb{C}$ with $|\omega|=1$. On $A$ we have $\omega|f|=f$, and on $L\setminus A$ we have $|\omega|f|-f|\leq2|f|<\varepsilon/2$. So $\|\omega|f|-f\|<\varepsilon$, and {prf:ref}`prop-almost-positive-transitive`(2) gives the claim.

Let $L^{+}$ be a chainable continuum. For every open cover there is a chain with union $L^{+}$ whose links are contained in members of the cover. Links $U_i$ and $U_j$ of a chain with $|i-j|\geq2$ are disjoint, so no point belongs to three links.
:::

(sec-punctured-pseudo-arc)=
## The pseudo-arc without a point

:::{prf:theorem} The punctured pseudo-arc
:label: thm-punctured-pseudo-arc-almost-transitive

Let $P$ be the pseudo-arc, $p\in P$, and $L=P\setminus\{p\}$.

1. The norm of $C_0(L,\mathbb{C})$ is almost transitive.
2. The space $C_0(L,\mathbb{R})$ is almost positive transitive, but its norm is not almost transitive.
:::

:::{prf:proof}
The space $L$ is an open subset of a compact metrizable space, so it is a locally compact Hausdorff space. By {prf:ref}`thm-one-point-uniqueness` we may identify $L^{+}$ with $P$ in such a way that $\infty=p$.

Let $f,g\in C_0(L,\mathbb{F})$ be unit vectors with $f\geq0$ and $g\geq0$, and let $\varepsilon>0$. Their extensions to $P$ vanish at $p$ and have the maximum $1$. Since $P$ is connected, they are continuous surjective maps from $P$ to $[0,1]$. By {prf:ref}`prop-marked-interval-approximation`(2) there is a homeomorphism $h\colon P\to P$ with $h(p)=p$ and $\|g\circ h-f\|<\varepsilon$. The restriction $\sigma$ of $h$ to $L$ is a homeomorphism of $L$ with $\|g\circ\sigma-f\|<\varepsilon$. So $C_0(L,\mathbb{F})$ is almost positive transitive for both fields by {prf:ref}`prop-almost-positive-transitive`(1).

The pseudo-arc is a chainable continuum, so $C_0(L,\mathbb{C})$ has almost polar decompositions by {prf:ref}`prop-almost-polar-decompositions`. Now {prf:ref}`prop-almost-positive-transitive`(3) gives (1). The second part of (2) is {prf:ref}`thm-real-c0-not-almost-transitive`.
:::

In particular $C_0(L,\mathbb{R})$ does not have almost polar decompositions, although $C_0(L,\mathbb{C})$ does.

(sec-transitive-c0)=
## Transitive norms on spaces of continuous functions

:::{prf:proposition} Points of spaces with transitive norm
:label: prop-transitive-no-gdelta-points

Let $L$ be a locally compact Hausdorff space with at least two points such that the norm of $C_0(L,\mathbb{F})$ is transitive. For no $x\in L$ is the set $\{x\}$ a $G_\delta$ subset of $L$. In particular no point of $L$ has a countable fundamental system of neighbourhoods, and $L$ is not metrizable.
:::

:::{prf:proof}
Let $x\in L$ be a point such that $\{x\}$ is a $G_\delta$ set. By {prf:ref}`thm-urysohn-locally-compact`(2) there is a continuous function $f\colon L\to[0,1]$ with compact support such that $f^{-1}(\{1\})=\{x\}$. Let $y\in L$ with $y\neq x$, and let $v\colon L\to[0,1]$ be a continuous function with compact support and $v(y)=1$. The function $g=\max\{f,v\}$ is a unit vector with $g(x)=g(y)=1$. By {prf:ref}`thm-isometries-c0` every surjective linear isometry $T$ has the form $Tf=\omega\cdot(f\circ\sigma)$, so $|Tf|$ has the value $1$ at only one point. Hence $Tf\neq g$, and the norm is not transitive.

If $x$ has a countable fundamental system of neighbourhoods, the intersection of their interiors is $\{x\}$, so $\{x\}$ is a $G_\delta$ set.
:::

:::{prf:corollary} Transitive commutative C*-algebras
:label: cor-transitive-commutative-cstar

1. For the pseudo-arc $P$ and $p\in P$ the norm of the separable commutative C*-algebra $C_0(P\setminus\{p\},\mathbb{C})$ is almost transitive, but not transitive.
2. There is a locally compact Hausdorff space $L$ with more than one point such that the norm of the commutative C*-algebra $C_0(L,\mathbb{C})$ is transitive. No point of such a space $L$ is a $G_\delta$ set, and $C_0(L,\mathbb{C})$ is not separable.
3. If $L$ is a locally compact Hausdorff space with more than one point, $C_0(L,\mathbb{F})$ is not isometric to a Hilbert space.
:::

:::{prf:proof}
(3) Let $x$ and $y$ be distinct points of $L$. There are continuous functions $u,v\colon L\to[0,1]$ with disjoint compact supports such that $u(x)=1$ and $v(y)=1$. Then $\|u\|=\|v\|=\|u+v\|=\|u-v\|=1$, which violates the parallelogram law ({prf:ref}`prop-parallelogram-law`).

(1) The norm is almost transitive by {prf:ref}`thm-punctured-pseudo-arc-almost-transitive`. The space $P\setminus\{p\}$ is metrizable and has more than one point, so the norm is not transitive by {prf:ref}`prop-transitive-no-gdelta-points`. The algebra is isometric to a subspace of $C(P)$, which is separable since $P$ is compact and metrizable ({prf:ref}`prop-separability-classical`).

(2) Let $A$ be the algebra in (1). By {prf:ref}`prop-ultrapower-transitive` a norm ultrapower of $A$ is a commutative C*-algebra with transitive norm that contains an isometric copy of $A$. By {prf:ref}`thm-commutative-gelfand-naimark` it is isomorphic to $C_0(L,\mathbb{C})$ for a locally compact Hausdorff space $L$. Since $A$ has dimension greater than one, $L$ has more than one point.

Let $L$ be any such space. By {prf:ref}`prop-transitive-no-gdelta-points` its points are not $G_\delta$ sets. If $C_0(L,\mathbb{C})$ were separable, $C(L^{+},\mathbb{C})$ would be separable too, because it is the sum of $C_0(L,\mathbb{C})$ and the constants ({prf:ref}`prop-vanishing-one-point`). Then $L^{+}$ would be metrizable by {prf:ref}`prop-separability-classical`, and so would be $L$, a contradiction.
:::

By {prf:ref}`prop-separable-almost-transitive-subspaces` every separable subset of a space $C_0(L,\mathbb{C})$ with transitive norm is contained in a separable commutative C*-algebra with almost transitive norm.

% history

The question whether a separable Banach space with transitive norm must be a Hilbert space goes back to Banach's book of 1932 and is often called Mazur's problem (p. 178 of {cite}`Wood1982`). It is still open (Problems 1.1 and 1.2, p. 407 of {cite}`CabelloFerencziRandrianantoanina2022`). Without separability, or with almost transitive norms, other spaces appear, such as $L^p[0,1]$ for $1\leq p<\infty$, $p\neq2$, and the Gurarij space (pp. 178–179 of {cite}`Wood1982`). Pełczyński and Rolewicz announced work on maximal norms at the International Congress of Mathematicians in Stockholm in 1962, and it was published in the book of Rolewicz (p. 177 of {cite}`Wood1982`). A norm is called maximal if no equivalent norm has a strictly larger group of isometries. In the second edition of the book, the theorems that the norm of $L^p[0,1]$ is almost transitive for $1<p<\infty$ and that every almost transitive norm is maximal are credited to the two authors (two theorems numbered 9.6.3, pp. 410–412 of {cite}`Rolewicz1985`). So is the example of a transitive norm on a nonseparable Banach space that is not a Hilbert space: the space $L^p$ of a disjoint union of uncountably many copies of $[0,1]$ with the Lebesgue measure, for $p\neq2$ (Proposition 9.6.7, pp. 414–415 of {cite}`Rolewicz1985`). According to the survey of Becerra Guerrero and Rodríguez Palacios of 2002, which states it for $1\leq p<\infty$, this was the first published example of its kind (Example 2.3, p. 5 of {cite}`BecerraRodriguez2002`). Greim, Jamison, and Kamińska determined in 1994 the measures $\mu$ for which the norm of $L^p(\mu)$ is almost transitive and those for which it is transitive, where $1\leq p<\infty$ and $p\neq2$. The norm is almost transitive if and only if, for any two sets of positive finite measure, the Boolean algebras of their measurable subsets modulo null sets are isomorphic. If the space has dimension at least two, and every set of infinite measure contains a set of positive finite measure, the norm is transitive if and only if in addition $\mu$ is not $\sigma$-finite (Theorems 1.2 and 1.3, pp. 478–479, with the definition of homogeneous measures on p. 476 of {cite}`GreimJamisonKaminska1994`). They also remarked that the ultrapower of a space with almost transitive norm along a nonprincipal ultrafilter on $\mathbb{N}$ has transitive norm (Remark, p. 479 of {cite}`GreimJamisonKaminska1994`). Greim and Rajagopalan wrote out the proof for the spaces $C_0(L)$ in 1997 (Proposition 4.1, p. 77 of {cite}`GreimRajagopalan1997`), and Cabello Sánchez for all Banach spaces in 1998 (Lemma 1.4, pp. 515–516 of {cite}`CabelloSanchez1998`).

Wood studied the symmetries of the norm of $C_0(L)$ in 1982. He proved that the norm is not almost transitive if $L$ is compact with more than one point, if $L$ has a nonempty subset that is compact and open, or if $L$ has a compact connected subset with nonempty interior, and wrote that the same is probably true for every locally compact Hausdorff space with more than one point (Section 3, p. 180 of {cite}`Wood1982`). This became known as Wood's conjecture. Wood also considered convex transitive norms, for which the unit ball is the closed convex hull of the orbit of every unit vector. Almost transitive norms have this property. He showed that then every finite subset of $L$ can be mapped into every nonempty open subset by a homeomorphism of $L$ (Theorem 3.1, p. 181 of {cite}`Wood1982`), which contains {prf:ref}`cor-dense-homeomorphism-orbits` for almost transitive norms. For complex scalars convex transitivity is much weaker than almost transitivity. Cabello Sánchez proved in 2005 that the norm of $C_0(L,\mathbb{C})$ is convex transitive for every connected manifold $L$ without boundary of dimension at least one (Theorem 1, p. 109 of {cite}`CabelloSanchez2005`), and by the result of Wood above none of these norms is almost transitive.

Greim and Rajagopalan proved Wood's conjecture for real scalars in 1997, which is {prf:ref}`thm-real-c0-not-almost-transitive`. They introduced positive transitivity and polar decompositions in their exact form and showed that the two properties together are equivalent to transitivity, which is the model of {prf:ref}`prop-almost-positive-transitive`(3) (Proposition 4.2, p. 77 of {cite}`GreimRajagopalan1997`). They also showed that a counterexample for almost transitive norms gives one for transitive norms, and found many properties of the spaces $L$ for which the norm is transitive, such as {prf:ref}`prop-transitive-no-gdelta-points` (Theorem 3.1, Proposition 4.1, and Section 4 of {cite}`GreimRajagopalan1997`). Cabello Sánchez reduced the complex case to spaces $L$ with metrizable one-point compactification (Corollary 2.2 of {cite}`CabelloSanchez1998`), by an argument like that of {prf:ref}`prop-separable-almost-transitive-subspaces`. An article of Cabello Sánchez of 2002 gives further conditions on $L$. If $L$ has more than one point, its one-point compactification $L^{+}$ is metrizable, and the norm of $C_0(L,\mathbb{C})$ is almost transitive, then $L$ and $L^{+}$ have dimension one (Theorem 2, p. 313 of {cite}`CabelloSanchez2002`). If the norm of $C_0(L,\mathbb{C})$ is transitive, with no assumption on $L^{+}$, every compact subset of $L$ has dimension at most one (Theorem 1, p. 312 of {cite}`CabelloSanchez2002`). The article also characterises almost positive transitivity by chains of nonempty compact sets, in which only consecutive sets may intersect. If $L$ has more than one point, $C_0(L,\mathbb{C})$ is almost positive transitive if and only if $L^{+}$ is connected and the following holds for any two chains that cover $L^{+}$, have the same length, and have $\infty$ in their first set: there is a homeomorphism of $L^{+}$ that fixes $\infty$ and maps each set of the first chain into the union of the corresponding set of the second chain and its neighbours (Theorem 3, pp. 315–316 of {cite}`CabelloSanchez2002`).

For complex scalars the conjecture is false. Kawamura {cite:p}`Kawamura2005` and Rambla {cite:p}`Rambla2006` proved independently that the norm of $C_0(P\setminus\{p\},\mathbb{C})$ is almost transitive for the pseudo-arc $P$. Kawamura was led to the pseudo-arc by the results of Cabello Sánchez of 2002, which he combines into a topological characterisation of the spaces $L$ with almost transitive norm among those whose one-point compactification is metrizable and has dimension one (Theorem 1.1, pp. 1–2 of {cite}`Kawamura2005`). Rambla worked with crooked chains, and also gave the necessary conditions of {prf:ref}`thm-almost-positive-transitive-indecomposable` and {prf:ref}`prop-moving-open-sets` for spaces $L$ with metrizable one-point compactification (Theorem 2.3 of {cite}`Rambla2006`). Boroński and Smith found a further example, which is the nonmetrizable pseudo-arc of Smith without a point, and showed that the pseudo-circle without a point is not an example for a dense set of points (Theorems 1.3 and 1.5 of {cite}`BoronskiSmith2018`). They state that the one-point compactification of $L$ has dimension one if it is metrizable and $C_0(L,\mathbb{C})$ is almost positive transitive (Theorem 1.4 of {cite}`BoronskiSmith2018`). They credit this to Cabello Sánchez, whose theorem assumes that the norm is almost transitive (Theorem 2, p. 313 of {cite}`CabelloSanchez2002`). They also ask for a characterisation of the spaces $L$ for which the norm is almost transitive (Problem 1.10 of {cite}`BoronskiSmith2018`).

Almost positive transitivity occurs without a name in an article of Cabello Sánchez of 1998 (p. 516 of {cite}`CabelloSanchez1998`). Almost polar decompositions are defined in an article of Cabello Sánchez of 2000, under the name of nearly polar decompositions (Definition 1.2, p. 277 of {cite}`CabelloSanchez2000`). The article shows that $C([0,1],\mathbb{C})$ has them and $C([0,1],\mathbb{R})$ does not (Lemma 1.3(b) and (c), p. 277 of {cite}`CabelloSanchez2000`). It also shows that, for a compact Hausdorff space $K$, the space $C(K,\mathbb{F})$ has almost polar decompositions if and only if its ultrapower along some, or equivalently every, nonprincipal ultrafilter on $\mathbb{N}$ has exact polar decompositions (Proposition 1.4, pp. 277–278 of {cite}`CabelloSanchez2000`). So there is a connected compact Hausdorff space $K$ such that $C(K,\mathbb{C})$ has exact polar decompositions and $C(K,\mathbb{R})$ does not (Proposition 1.5, p. 278 of {cite}`CabelloSanchez2000`). Greim and Rajagopalan had remarked that Wood's conjecture would also hold for complex scalars if $C_0(L,\mathbb{R})$ had polar decompositions whenever $C_0(L,\mathbb{C})$ has them (p. 77 of {cite}`GreimRajagopalan1997`). This fails also for spaces that are not compact, for instance for $K$ without one of its points (Remark 1.6, p. 278 of {cite}`CabelloSanchez2000`). Almost positive transitivity is defined in the article of Cabello Sánchez of 2002 (p. 314 of {cite}`CabelloSanchez2002`). Rambla refers to the articles of 2000 and 2002 for the terminology (p. 660 of {cite}`Rambla2006`). The equivalence in {prf:ref}`prop-almost-positive-transitive`(3) is stated without proof by Cabello Sánchez (p. 315 of {cite}`CabelloSanchez2002`), by Kawamura (p. 3 of {cite}`Kawamura2005`), by Rambla (p. 660 of {cite}`Rambla2006`), and by Boroński and Smith (p. 1737 of {cite}`BoronskiSmith2018`). For metrizable $L^{+}$, Cabello Sánchez remarks that, by the proof of the theorem on the dimension, $C_0(L,\mathbb{C})$ has almost polar decompositions if and only if the dimension of $L^{+}$ is at most one (p. 315 of {cite}`CabelloSanchez2002`). Kawamura wrote out a proof that dimension one is sufficient (Lemma 2.1, pp. 3–4 of {cite}`Kawamura2005`). Rambla also remarks that the isometries in the definition of almost positive transitivity can be taken to be compositions with homeomorphisms, and that under this condition a space $L$ with more than one point is not compact and $L^{+}$ is connected (p. 660 of {cite}`Rambla2006`). Cabello Sánchez had proved the connectedness in 2002, as part of the theorem on chains (Theorem 3, p. 315 of {cite}`CabelloSanchez2002`). {prf:ref}`lem-circle-extension-covering-dimension-one` is the case of dimension one of a classical theorem of dimension theory, which Engelking credits to Hemmingsen, Alexandroff, and Dowker (pp. 233 and 236 of {cite}`Engelking1978`).

Rambla's theorem on the pseudo-arc is true, but some auxiliary statements of the article are false as printed: Lemma 2.2, on functions with a prescribed sublevel set; part (2) of Theorem 2.3, if empty open sets are admitted; and Corollary 2.8, on homeomorphisms that move two points. This was pointed out in a preprint of Lupini posted on Zenodo {cite:p}`LupiniCrooked2026`, which has not been refereed. The preprint gives the criterion of {prf:ref}`lem-closed-sublevel-set` and the counterexample of {prf:ref}`ex-closed-sublevel-set`, proves {prf:ref}`thm-almost-positive-transitive-indecomposable` and {prf:ref}`prop-moving-open-sets` without the assumption that the one-point compactification is metrizable, and gives a proof of the approximation of functions on the pseudo-arc that does not use the false statements. The statements on chains are on Page [](#sec-chains-in-the-pseudo-arc).

The proof of {prf:ref}`thm-real-c0-not-almost-transitive` is that of Greim and Rajagopalan, and the proof of {prf:ref}`prop-almost-polar-decompositions` is that of Rambla (Theorem 3.2 of {cite}`Rambla2006`). Most of the other proofs follow the preprint. {prf:ref}`thm-isometries-c0` is proved with the extreme points of the unit ball of the dual space, as in the book of Conway for compact spaces (Chapter VI, Theorem 2.1 of {cite}`Conway1990`). Behrends sketches this proof and two others for locally compact spaces (pp. 138–140 of {cite}`Behrends1979`). Banach had proved the theorem for real functions on compact metric spaces (pp. 170–172 of {cite}`Banach1932`), and Wood and the later authors use it without proof. In {prf:ref}`thm-punctured-pseudo-arc-almost-transitive` the approximation of one function by another is taken from {prf:ref}`prop-marked-interval-approximation`.
