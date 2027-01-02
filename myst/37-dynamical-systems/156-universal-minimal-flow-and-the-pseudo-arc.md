(sec-universal-minimal-flow-of-the-homeomorphism-group-of-the-pseudo-arc)=
# The universal minimal flow of the homeomorphism group of the pseudo-arc

The universal minimal flow of the homeomorphism group of the pseudo-arc is the pseudo-arc itself, on which the group acts by evaluation. So a compact space on which this group acts continuously and minimally is either a single point or a copy of the pseudo-arc. The reason is that the stabiliser of a point of the pseudo-arc is extremely amenable: it has a fixed point in every compact space on which it acts continuously. The proof first treats the homeomorphisms that map every subcontinuum through the given point onto itself. It approximates the group of these homeomorphisms by families that are indexed by finite groups with a spectral gap.

This page contains

1. the theorem that the stabiliser $H_p$ of a point $p$ of the pseudo-arc $P$ and the rooted-chain kernel $N_p$ are extremely amenable ({prf:ref}`thm-point-stabilisers-pseudo-arc-extremely-amenable`), and the finite models on which its proof rests ({prf:ref}`prop-finite-models-rooted-chain-kernel`, {prf:ref}`prop-finite-quotients-with-spectral-gap`, and {prf:ref}`prop-expanding-finite-models`);
2. the theorem that $P$ is the universal minimal flow of $\mathrm{Homeo}(P)$ ({prf:ref}`thm-umf-homeomorphism-group-pseudo-arc`), and the list of all minimal flows of this group ({prf:ref}`cor-minimal-flows-homeomorphism-group-pseudo-arc`);
3. the definition of strongly proximal flows and of the universal Furstenberg boundary ({prf:ref}`def-strongly-proximal-flow`), and the corollary that $P$ is the universal Furstenberg boundary of $\mathrm{Homeo}(P)$ and that this group is not amenable ({prf:ref}`cor-furstenberg-boundary-pseudo-arc`);
4. the amenability of the isometry group of $C_0(P\setminus\{p\})$ ({prf:ref}`prop-isometry-group-punctured-pseudo-arc-amenable`);
5. the theorem that the groups $N_p$, $H_p$, and $\mathrm{Homeo}(P)$ have only trivial unitary representations ({prf:ref}`thm-unitary-representations-pseudo-arc-groups`), with its consequences for invariant measures and for homomorphisms to locally compact groups ({prf:ref}`cor-invariant-measures-pseudo-arc-groups`);
6. the proposition that none of these three groups is Roelcke precompact ({prf:ref}`prop-pseudo-arc-groups-not-roelcke-precompact`);
7. an approximate Ramsey theorem for walks ({prf:ref}`thm-approximate-ramsey-walks`) and an example that shows that the exact statement fails ({prf:ref}`ex-walks-no-exact-ramsey-theorem`).

In this page $I$ is the interval $[0,1]$, $P$ is a pseudo-arc, and $d$ stands for a metric that defines the topology of $P$. For maps $f$ and $g$ from the same space to a metric space, $\|f-g\|$ is the supremum of the distances of $f(x)$ and $g(x)$. So $\|g-h\|=\sup_{x\in P}d(g(x),h(x))$ for homeomorphisms $g$ and $h$ of $P$. This metric defines the topology of $\mathrm{Homeo}(P)$, and it is invariant under multiplication from the right, that is, $\|gk-hk\|=\|g-h\|$. In particular $\|h^{-1}-\mathrm{id}\|=\|\mathrm{id}-h\|$. For $p\in P$ the group $H_p=\{h\in\mathrm{Homeo}(P):h(p)=p\}$ is the stabiliser of $p$, and $N_p$ is the group of the homeomorphisms $h$ with $h(D)=D$ for every subcontinuum $D$ that contains $p$ ({prf:ref}`def-rooted-chain`). Topological groups and compact spaces are Hausdorff, and groups act from the left.

(sec-umf-pseudo-arc-small-steps)=
## Interval maps and small steps

Let $w$ be a normalised Whitney map on the space $\mathcal{C}(P)$ of subcontinua of $P$. The subcontinua that contain $p$ form the rooted chain $(D_t)_{t\in I}$, with $w(D_t)=t$, $D_0=\{p\}$, and $D_1=P$. We use functions from $P$ to $I$ as rulers that measure distances in $P$ and positions in this chain at the same time.

:::{prf:lemma} Interval maps that control distances and levels
:label: lem-controlling-interval-map

Let $P$ be a pseudo-arc, $d$ a metric that defines its topology, $p\in P$, and $w\colon\mathcal{C}(P)\to I$ a normalised Whitney map, with the rooted chain $(D_t)_{t\in I}$ of {prf:ref}`def-rooted-chain`. For a continuous function $f\colon P\to I$ and $t\in I$ put $m_f(t)=\max_{a\in D_t}f(a)$. For every $\alpha>0$ there are a continuous surjection $\pi\colon P\to I$ with $\pi(p)=0$ and a number $\beta>0$ such that $m_\pi$ is an increasing homeomorphism of $I$ and

$$
|\pi(x)-\pi(y)|<\beta\ \Longrightarrow\ d(x,y)<\alpha,\qquad
|m_\pi(s)-m_\pi(t)|<\beta\ \Longrightarrow\ |s-t|<\alpha
$$

for all $x,y\in P$ and $s,t\in I$. Moreover $\pi(D_t)=[0,m_\pi(t)]$ for every $t\in I$.
:::

:::{prf:proof}
The pseudo-arc $P$ is indecomposable, so by {prf:ref}`thm-composants`(2) there is a point $x$ outside the composant of $p$. {prf:ref}`lem-increasing-maxima-rooted-chain`(3) gives a surjective $\alpha$-map $\pi\colon P\to I$ with $\pi(p)=0$ such that $m_\pi$ is an increasing homeomorphism of $I$. By {prf:ref}`prop-epsilon-maps`(1) the first implication holds for some $\beta>0$. The second one holds for some $\beta>0$ because $m_\pi^{-1}$ is uniformly continuous ({prf:ref}`thm-heine-cantor`). The smaller of the two numbers satisfies both. The set $\pi(D_t)$ is compact and connected, it contains $\pi(p)=0$, and its maximum is $m_\pi(t)$. So it is $[0,m_\pi(t)]$.
:::

:::{prf:lemma} Small steps down the rooted chain
:label: lem-steps-down-the-rooted-chain

Let $P$ be a pseudo-arc, $d$ a metric that defines its topology, $p\in P$, and $w\colon\mathcal{C}(P)\to I$ a normalised Whitney map, with the rooted chain $(D_t)_{t\in I}$ of {prf:ref}`def-rooted-chain`. For every $\delta>0$ there are an integer $R\geq1$, numbers $1=t_0>t_1>\dots>t_R=0$, and continuous maps $k_j\colon D_{t_j}\to D_{t_{j+1}}$ for $0\leq j<R$ such that $k_j(p)=p$ and $d(k_j(x),x)<\delta$ for every $x\in D_{t_j}$.
:::

:::{prf:proof}
The map $t\mapsto D_t$ is continuous for the Hausdorff metric, and $D_0=\{p\}$ ({prf:ref}`prop-rooted-chain-basic-properties`(1)). So there is $a\in(0,1)$ such that $d(x,p)<\delta$ for every $x\in D_a$. Take $\pi$ and $\beta$ from {prf:ref}`lem-controlling-interval-map` for $\alpha=\delta$. The function $m_\pi$ is an increasing homeomorphism of $I$. So we can choose $1=t_0>t_1>\dots>t_{R-1}=a$ with $m_\pi(t_j)-m_\pi(t_{j+1})<\beta/2$ for $0\leq j<R-1$, and we put $t_R=0$.

Let $0\leq j<R-1$, $u=t_j$, and $v=t_{j+1}$. Then $m_\pi(u)>m_\pi(v)>0$. The continua $D_u$ and $D_v$ are nondegenerate, so they are pseudo-arcs by {prf:ref}`thm-pseudo-arc-subcontinua`(1). By the last statement of {prf:ref}`lem-controlling-interval-map` the functions $g=\pi|_{D_u}/m_\pi(u)$ and $f=\pi|_{D_v}/m_\pi(v)$ are continuous surjections onto $I$, and they vanish at $p$. {prf:ref}`prop-marked-interval-approximation` gives a homeomorphism $k_j\colon D_u\to D_v$ with $k_j(p)=p$ and $\|f\circ k_j-g\|<\beta/2$. For $x\in D_u$ we get

$$
|\pi(k_j(x))-\pi(x)|\leq m_\pi(v)\,|f(k_j(x))-g(x)|+|m_\pi(v)-m_\pi(u)|\,g(x)<\frac\beta2+\frac\beta2=\beta ,
$$

hence $d(k_j(x),x)<\delta$. Finally let $k_{R-1}\colon D_a\to D_0$ be the constant map with value $p$. It moves every point by less than $\delta$ by the choice of $a$.
:::

(sec-umf-pseudo-arc-finite-models)=
## Finite models of the rooted-chain kernel

We now show that finitely many elements of $N_p$ act approximately, by left multiplication, like permutations of a finite family of elements of $N_p$. The index set of the family is a finite quotient of a free product. Its elements are reached from the identity by words, and the next lemma describes their lengths.

:::{prf:lemma} Word length in a free product with a free group
:label: lem-words-in-a-free-product

Let $\Lambda$ be a group with a generating set $S$, let $F$ be a free group with the basis $a_1,\dots,a_m$, where $m\geq1$, and let $\Gamma=\Lambda*F$ be the free product.

1. Every $\gamma\in\Gamma$ can be written in exactly one way as

   $$
   \gamma=\lambda_0\,a_{i_1}^{\varepsilon_1}\,\lambda_1\,a_{i_2}^{\varepsilon_2}\,\lambda_2\cdots a_{i_k}^{\varepsilon_k}\,\lambda_k
   $$

   with $k\geq0$, $\lambda_j\in\Lambda$, $i_j\in\{1,\dots,m\}$, and $\varepsilon_j\in\{1,-1\}$ such that there is no $j$ with $1\leq j<k$, $\lambda_j=1$, $i_{j+1}=i_j$, and $\varepsilon_{j+1}=-\varepsilon_j$.
2. Let $|\gamma|$ be the word length of $\gamma\in\Gamma$ for the generating set $S\cup\{a_1,\dots,a_m\}$, and $|\lambda|_S$ the word length of $\lambda\in\Lambda$ for $S$. For the expression in (1) we have $|\gamma|=k+\sum_{j=0}^k|\lambda_j|_S$.
:::

:::{prf:proof}
Let $\Omega$ be the set of all sequences $\omega=(\lambda_0;i_1,\varepsilon_1,\lambda_1;\dots;i_k,\varepsilon_k,\lambda_k)$ that satisfy the condition in (1), and let $[\omega]\in\Gamma$ be the corresponding product. The group $\Lambda$ acts on $\Omega$ by multiplication of the first entry $\lambda_0$ from the left. For $1\leq i\leq m$ and $\varepsilon\in\{1,-1\}$ we define a map $A_i^\varepsilon\colon\Omega\to\Omega$. If $k\geq1$, $\lambda_0=1$, $i_1=i$, and $\varepsilon_1=-\varepsilon$, then $A_i^\varepsilon(\omega)=(\lambda_1;i_2,\varepsilon_2,\lambda_2;\dots;i_k,\varepsilon_k,\lambda_k)$. In all other cases $A_i^\varepsilon(\omega)=(1;i,\varepsilon,\lambda_0;i_1,\varepsilon_1,\lambda_1;\dots;i_k,\varepsilon_k,\lambda_k)$. The new sequence satisfies the condition in both cases.

We claim that $A_i^{-\varepsilon}A_i^\varepsilon(\omega)=\omega$. In the second case this is clear from the definition. In the first case the sequence $A_i^\varepsilon(\omega)$ begins with $\lambda_1$. By the condition on $\omega$ it is not true that $\lambda_1=1$, $i_2=i$, and $\varepsilon_2=\varepsilon$. So the second rule applies to $A_i^{-\varepsilon}$, and it gives back $\omega$. Hence $A_i^{1}$ and $A_i^{-1}$ are inverse bijections. By the universal property of the free product there is an action of $\Gamma$ on $\Omega$ in which $\Lambda$ acts as described and $a_i$ acts as $A_i^{1}$. We have $[\gamma\omega]=\gamma[\omega]$ for $\gamma\in\Lambda$ and for $\gamma=a_i^{\pm1}$, and so for all $\gamma\in\Gamma$.

(1) Let $\omega_0=(1)$ be the sequence with $k=0$ and $\lambda_0=1$. Then $\gamma=\gamma[\omega_0]=[\gamma\omega_0]$, which is an expression as required. For uniqueness we show $[\omega]\,\omega_0=\omega$ for every $\omega\in\Omega$. We apply the factors of the product $[\omega]$ to $\omega_0$ one after the other, from the right to the left. By the condition on $\omega$ the second rule applies to each factor $a_{i_j}^{\varepsilon_j}$, so the result is $\omega$.

(2) Let $\ell(\omega)=k+\sum_j|\lambda_j|_S$. Clearly $|[\omega]|\leq\ell(\omega)$. If $c$ is an element of $S\cup\{a_1,\dots,a_m\}$ or the inverse of one, then $\ell(c\,\omega)\leq\ell(\omega)+1$. So $\ell(\gamma\omega_0)\leq|\gamma|$ for every $\gamma\in\Gamma$. For $\gamma=[\omega]$ this says $\ell(\omega)\leq|[\omega]|$ by the proof of (1).
:::

:::{prf:proposition} Finite models of the rooted-chain kernel
:label: prop-finite-models-rooted-chain-kernel

Let $P$ be a pseudo-arc, $d$ a metric that defines its topology, $p\in P$, and $N_p$ the rooted-chain kernel at $p$ ({prf:ref}`def-rooted-chain`). For $g,h\in\mathrm{Homeo}(P)$ let $\|g-h\|=\sup_{x\in P}d(g(x),h(x))$. Let $g_1,\dots,g_m\in N_p$ with $m\geq1$, and let $\varepsilon>0$. There is an integer $R\geq1$ with the following property.

Let $\Lambda$ be a group with a generating set $S$, let $F$ be a free group with the basis $a_1,\dots,a_m$, and let $\varphi\colon\Lambda*F\to Z$ be a homomorphism to a finite group $Z$ that is injective on the set of elements whose word length for the generating set $S\cup\{a_1,\dots,a_m\}$ is at most $R+1$. Then there are homeomorphisms $n_z\in N_p$ for $z\in Z$ such that

$$
\|g_in_z-n_{\varphi(a_i)z}\|<\varepsilon\qquad\text{and}\qquad\|n_z-n_{\varphi(s)z}\|<\varepsilon
$$

for all $z\in Z$, $1\leq i\leq m$, and $s\in S$.
:::

:::{prf:proof}
*Step 1: constants.* Fix a normalised Whitney map on $\mathcal{C}(P)$ ({prf:ref}`lem-whitney-map-exists`), with the rooted chain $(D_t)_{t\in I}$ and the homomorphism $\theta=\theta_p\colon H_p\to\mathrm{Homeo}_+(I)$. Put $\eta=\varepsilon/5$. By uniform continuity there is $\delta\in(0,\eta]$ such that

$$
d(x,y)<\delta\ \Longrightarrow\ d(g_i(x),g_i(y))<\eta\qquad(x,y\in P,\ 1\leq i\leq m).
$$

Apply {prf:ref}`lem-steps-down-the-rooted-chain` with this $\delta$. It gives $R$, the numbers $t_0,\dots,t_R$, and the maps $k_0,\dots,k_{R-1}$. Let $\Lambda$, $S$, $F$, $Z$, and $\varphi$ be as in the statement, let $\Gamma=\Lambda*F$, and let $|\gamma|$ be the word length.

*Step 2: maps with small defect.* For $\gamma\in\Gamma$ with $|\gamma|\leq R$ we define a continuous map $F_\gamma\colon P\to D_{t_{|\gamma|}}$ with $F_\gamma(p)=p$. We use the expression $\gamma=\lambda_0a_{i_1}^{\varepsilon_1}\lambda_1\cdots a_{i_k}^{\varepsilon_k}\lambda_k$ of {prf:ref}`lem-words-in-a-free-product`(1) and induction on $k$. Write $\gamma=\lambda_0v$, where $v=1$ if $k=0$ and $v=a_{i_1}^{\varepsilon_1}v'$ with $v'=\lambda_1a_{i_2}^{\varepsilon_2}\cdots\lambda_k$ if $k\geq1$. By {prf:ref}`lem-words-in-a-free-product`(2) we have $|\gamma|=|\lambda_0|_S+|v|$, and $|v|=|v'|+1$ if $k\geq1$. Put

$$
F_1=\mathrm{id}_P,\qquad F_v=k_{|v'|}\circ g_{i_1}^{\varepsilon_1}\circ F_{v'}\quad(k\geq1),\qquad
F_{\lambda_0v}=k_{|\gamma|-1}\circ\dots\circ k_{|v|+1}\circ k_{|v|}\circ F_v .
$$

This makes sense because $g_{i_1}^{\varepsilon_1}\in N_p$ maps $D_{t_{|v'|}}$ onto itself. If $|\gamma|=R$, then $F_\gamma$ is the constant map with value $p$, since $D_{t_R}=\{p\}$.

Let $c\in S\cup\{a_1,\dots,a_m\}$, and put $g_c=g_i$ if $c=a_i$ and $g_c=\mathrm{id}$ if $c\in S$. We claim that

$$
d\bigl(g_c(F_\gamma(x)),F_{c\gamma}(x)\bigr)<\eta\qquad\text{for all }x\in P\text{ and }\gamma\in\Gamma\text{ with }|\gamma|\leq R\text{ and }|c\gamma|\leq R .
$$ (eq-finite-models-word-defect)

Let $\gamma=\lambda_0v$ as above. First let $c\in S$. Then $c\gamma=(c\lambda_0)v$, and the numbers $|c\lambda_0|_S$ and $|\lambda_0|_S$ differ by at most $1$. So $F_{c\gamma}$ and $F_\gamma$ are equal, or one of them is obtained from the other by composition with one map $k_j$. This map moves points by less than $\delta\leq\eta$. Now let $c=a_i$. If $\lambda_0=1$ and $v=a_i^{-1}v'$, then $c\gamma=v'$. For $y=g_i^{-1}(F_{v'}(x))$ we have $F_\gamma(x)=k_{|v'|}(y)$ and $F_{c\gamma}(x)=g_i(y)$. Since $d(k_{|v'|}(y),y)<\delta$, the choice of $\delta$ gives {eq}`eq-finite-models-word-defect`. In all other cases $a_i\gamma$ is the expression of $c\gamma$ as in {prf:ref}`lem-words-in-a-free-product`(1), so $F_{c\gamma}=k_{|\gamma|}\circ g_i\circ F_\gamma$, and this differs from $g_i\circ F_\gamma$ by less than $\delta\leq\eta$.

For $z\in Z$ let $F_z=F_\gamma$ if there is $\gamma\in\Gamma$ with $|\gamma|\leq R$ and $\varphi(\gamma)=z$. This $\gamma$ is unique. If there is none, let $F_z$ be the constant map with value $p$. We claim that

$$
d\bigl(g_c(F_z(x)),F_{\varphi(c)z}(x)\bigr)<\eta\qquad\text{for all }x\in P,\ z\in Z,\text{ and }c\in S\cup\{a_1,\dots,a_m\}.
$$ (eq-finite-models-defect)

Let $B$ be the set of all $\gamma\in\Gamma$ with $|\gamma|\leq R$. Suppose that $z=\varphi(\gamma)$ and $\varphi(c)z=\varphi(\gamma')$ with $\gamma,\gamma'\in B$. Then $\varphi(c\gamma)=\varphi(\gamma')$ and $|c\gamma|\leq R+1$, so $c\gamma=\gamma'$, and {eq}`eq-finite-models-word-defect` applies. Suppose that $z=\varphi(\gamma)$ with $\gamma\in B$ but $\varphi(c)z\notin\varphi(B)$. Then $|c\gamma|=R+1$, hence $|\gamma|=R$, and both maps in {eq}`eq-finite-models-defect` are constant with value $p$. The case that $z\notin\varphi(B)$ and $\varphi(c)z=\varphi(\gamma')$ with $\gamma'\in B$ is similar: then $z=\varphi(c^{-1}\gamma')$, so $|c^{-1}\gamma'|=R+1$ and $|\gamma'|=R$. If neither $z$ nor $\varphi(c)z$ belongs to $\varphi(B)$, both maps are again constant with value $p$.

*Step 3: configurations.* Let $Y$ be the set of all $y=(y_z)_{z\in Z}\in P^Z$ with $d(g_c(y_z),y_{\varphi(c)z})<\eta$ for all $z\in Z$ and $c\in S\cup\{a_1,\dots,a_m\}$. For $b\in Z$ define $\tau_b\colon P^Z\to P^Z$ by $(\tau_by)_z=y_{zb}$. Since multiplications from the left and from the right commute, $\tau_b(Y)\subseteq Y$. Let $\Phi(x)=(F_z(x))_{z\in Z}$ for $x\in P$. By {eq}`eq-finite-models-defect` the sets

$$
C_a=\bigcup_{b\in Z}\tau_b(\Phi(D_a))\qquad(a\in I)
$$

are contained in $Y$. Each $C_a$ is compact. It is connected, since each of the sets $\tau_b(\Phi(D_a))$ is connected and contains the point $\overline p$ with all coordinates equal to $p$. Moreover $C_0=\{\overline p\}$ and $C_a\subseteq C_{a'}$ for $a\leq a'$. For each $z\in Z$ we have

$$
\{y_z:y\in C_a\}=\bigcup_{b\in Z}F_{zb}(D_a)=\bigcup_{c\in Z}F_c(D_a),
$$

and this set does not depend on $z$. It contains $D_a$, because $F_z=\mathrm{id}_P$ for the identity element $z$ of $Z$.

*Step 4: a ruler.* The homomorphism $\theta$ is open and surjective by {prf:ref}`thm-rooted-chain-action`(1). So there is $\varrho>0$ such that every $u\in\mathrm{Homeo}_+(I)$ with $\|u-\mathrm{id}\|<\varrho$ is equal to $\theta(\sigma)$ for some $\sigma\in H_p$ with $\|\sigma-\mathrm{id}\|<\delta$. Take $\pi$ and $\beta$ from {prf:ref}`lem-controlling-interval-map` for $\alpha=\min\{\delta,\varrho\}$, and let $J\geq1$ be an integer with $1/J<\beta/3$. For $a\in I$ let

$$
M(a)=\max_{y\in C_a}\pi(y_z)=\max_{c\in Z}\,\max_{x\in D_a}\pi(F_c(x)) .
$$

By Step 3 this number does not depend on $z$. The function $M$ is continuous and nondecreasing by {prf:ref}`lem-increasing-maxima-rooted-chain`(1), and $M(0)=\pi(p)=0$ and $M(1)=1$. For $0\leq j\leq J$ let $a_j$ be the least $a\in I$ with $M(a)=j/J$. Then $0=a_0<a_1<\dots<a_J$.

*Step 5: a path through the configurations.* We claim that there are points $y^0,y^1,\dots,y^n$ of $Y$ and integers $0=n_0<n_1<\dots<n_J=n$ with the following properties.

- (a) $y^0=\overline p$, and $|\pi(y^r_z)-\pi(y^{r-1}_z)|<\beta/3$ for all $z\in Z$ and $1\leq r\leq n$.
- (b) If $0\leq j\leq J$ and $0\leq r\leq n_j$, then $\pi(y^r_z)\leq j/J$ for all $z\in Z$.
- (c) If $1\leq j\leq J$ and $z\in Z$, then $\pi(y^r_z)=j/J$ for some $r$ with $n_{j-1}\leq r\leq n_j$.

In the connected space $C_a$ any two points can be joined by a finite sequence of points of $C_a$ in which consecutive points satisfy the inequality in (a). Indeed, the set of the points that can be reached in this way from a given point is open in $C_a$, and so is its complement. We start with $y^0=\overline p$, the only point of $C_{a_0}$. So (b) holds for $j=0$. Suppose that the points up to the index $n_{j-1}$ have been chosen, and that the last one belongs to $C_{a_{j-1}}$. Since $C_{a_{j-1}}\subseteq C_{a_j}$, we can continue with points of $C_{a_j}$ and visit, for every $z\in Z$, a point $y$ of $C_{a_j}$ with $\pi(y_z)=M(a_j)=j/J$. Let $n_j$ be the index at which all these points have been visited. Then (c) holds for $j$, and (b) holds because $\pi(y_z)\leq M(a_j)$ for $y\in C_{a_j}$. We have $n_j>n_{j-1}$ by (b) for $j-1$.

Choose $0=v_0<v_1<\dots<v_n=1$ with $v_{n_j}=j/J$ for $0\leq j\leq J$. For $z\in Z$ let $f_z\colon I\to I$ be the continuous function with $f_z(v_r)=\pi(y^r_z)$ for $0\leq r\leq n$ that is affine on each interval $[v_{r-1},v_r]$. Then $f_z(0)=0$, and $f_z$ takes the value $1$ by (c) for $j=J$. So $f_z$ is surjective. Let $v\in[(j-1)/J,j/J]$ with $1\leq j\leq J$. The maximum of $f_z$ on $[0,v]$ is at least $(j-1)/J$ by (c) for $j-1$ (and since $f_z\geq0$ if $j=1$), and it is at most $j/J$ by (b). Hence

$$
\Bigl|\max_{0\leq u\leq v}f_z(u)-v\Bigr|\leq\frac1J<\frac\beta3\qquad(z\in Z,\ v\in I).
$$ (eq-finite-models-running-maximum)

*Step 6: homeomorphisms.* Let $z\in Z$. The functions $f_z\circ\pi$ and $\pi$ are continuous surjections from $P$ to $I$ that vanish at $p$. By {prf:ref}`prop-marked-interval-approximation` there is $h_z\in H_p$ with $\|\pi\circ h_z-f_z\circ\pi\|<\beta/3$. For $t\in I$ we have $\pi(D_t)=[0,m_\pi(t)]$, so $m_{f_z\circ\pi}(t)$ is the maximum of $f_z$ on $[0,m_\pi(t)]$. With {prf:ref}`lem-increasing-maxima-rooted-chain`(1) and {eq}`eq-finite-models-running-maximum` we get

$$
|m_\pi(\theta(h_z)(t))-m_\pi(t)|\leq|m_{\pi\circ h_z}(t)-m_{f_z\circ\pi}(t)|+|m_{f_z\circ\pi}(t)-m_\pi(t)|<\frac\beta3+\frac\beta3<\beta .
$$

So $|\theta(h_z)(t)-t|<\alpha\leq\varrho$ for every $t\in I$. By the choice of $\varrho$ there is $\sigma_z\in H_p$ with $\theta(\sigma_z)=\theta(h_z)$ and $\|\sigma_z-\mathrm{id}\|<\delta$. Put $n_z=\sigma_z^{-1}h_z$. This homeomorphism belongs to the kernel $N_p$ of $\theta$, and $\|n_z-h_z\|=\|\sigma_z^{-1}-\mathrm{id}\|<\delta$.

*Step 7: estimate.* Let $x\in P$. Choose $r\geq1$ with $\pi(x)\in[v_{r-1},v_r]$, and let $y=y^r\in Y$. By (a) and the choice of $h_z$ we have for every $z\in Z$

$$
|\pi(h_z(x))-\pi(y_z)|\leq|\pi(h_z(x))-f_z(\pi(x))|+|f_z(\pi(x))-f_z(v_r)|<\frac\beta3+\frac\beta3<\beta .
$$

Hence $d(h_z(x),y_z)<\alpha\leq\delta$ for every $z\in Z$. Let $c\in S\cup\{a_1,\dots,a_m\}$ and $z'=\varphi(c)z$. By the choice of $\delta$ and since $y\in Y$, each of the five distances between consecutive points of the sequence

$$
g_c(n_z(x)),\quad g_c(h_z(x)),\quad g_c(y_z),\quad y_{z'},\quad h_{z'}(x),\quad n_{z'}(x)
$$

is less than $\eta$. So $d(g_c(n_z(x)),n_{z'}(x))<5\eta=\varepsilon$ for every $x\in P$. As $P$ is compact, $\|g_cn_z-n_{z'}\|<\varepsilon$.
:::

The elements of $S$ in {prf:ref}`prop-finite-models-rooted-chain-kernel` correspond to the identity of $N_p$. They do not add anything to the action, but they connect the index set $Z$ by steps along which the homeomorphisms $n_z$ change only a little. We shall choose $\Lambda$ and $Z$ so that these steps have a spectral gap.

(sec-umf-pseudo-arc-spectral-gap)=
## Finite quotients with a spectral gap

We need finite quotients of a free product $\Lambda*F$ that are injective on large balls while the image of $S$ keeps a spectral gap that does not depend on the radius. For $\Lambda=\operatorname{SL}_3(\mathbb{Z})$ the gap comes from Kazhdan's property (T), and the quotients come from a representation of $\Lambda*F$ by rational matrices that is injective on a given ball.

:::{prf:lemma} Rational matrices without short relations
:label: lem-matrices-without-short-relations

Let $m,L\geq1$ be integers, and let $E$ be a finite set of matrices in $\operatorname{GL}_3(\mathbb{Q})$, none of which is a multiple of the identity matrix. There are $a_1,\dots,a_m\in\operatorname{SL}_3(\mathbb{Q})$ such that

$$
\lambda_0\,a_{i_1}^{\varepsilon_1}\,\lambda_1\,a_{i_2}^{\varepsilon_2}\,\lambda_2\cdots a_{i_k}^{\varepsilon_k}\,\lambda_k\neq1
$$

whenever $1\leq k\leq L$, $i_j\in\{1,\dots,m\}$, $\varepsilon_j\in\{1,-1\}$, $\lambda_j\in E\cup\{1\}$, and there is no $j$ with $1\leq j<k$, $\lambda_j=1$, $i_{j+1}=i_j$, and $\varepsilon_{j+1}=-\varepsilon_j$.
:::

:::{prf:proof}
For $h_1,\dots,h_m\in\operatorname{GL}_3(\mathbb{Q})$ let $u_i^{1},u_i^{0},u_i^{-1}$ be the columns of $h_i$ and $\phi_i^{1},\phi_i^{0},\phi_i^{-1}$ the rows of $h_i^{-1}$, in this order. So $\phi_i^e u_i^{e'}$ is $1$ if $e=e'$ and $0$ otherwise. For a rational number $t>0$ put

$$
a_i(t)=h_i\begin{pmatrix}t&0&0\\0&1&0\\0&0&t^{-1}\end{pmatrix}h_i^{-1}\in\operatorname{SL}_3(\mathbb{Q}).
$$

For $\varepsilon\in\{1,-1\}$ we have

$$
a_i(t)^{\varepsilon}=t\,u_i^{\varepsilon}\phi_i^{\varepsilon}+u_i^0\phi_i^0+t^{-1}u_i^{-\varepsilon}\phi_i^{-\varepsilon}.
$$

In the product of the statement, with $a_i=a_i(t)$, every entry is a polynomial in $t$ and $t^{-1}$. The matrix of the coefficients of $t^k$ is

$$
\Bigl(\prod_{j=1}^{k-1}\phi_{i_j}^{\varepsilon_j}\lambda_ju_{i_{j+1}}^{\varepsilon_{j+1}}\Bigr)\,\lambda_0u_{i_1}^{\varepsilon_1}\,\phi_{i_k}^{\varepsilon_k}\lambda_k .
$$

The column $\lambda_0u_{i_1}^{\varepsilon_1}$ and the row $\phi_{i_k}^{\varepsilon_k}\lambda_k$ are not $0$. Suppose that

$$
\phi_i^{e}\,\mu\,u_{i'}^{e'}\neq0\qquad\text{if }(\mu,i',e')\neq(1,i,-e)
$$ (eq-matrices-transversality)

for all $\mu\in E\cup\{1\}$, $i,i'\in\{1,\dots,m\}$, and $e,e'\in\{1,-1\}$.
Then the coefficient matrix of $t^k$ is not $0$ for any of the products in the statement. As $k\geq1$, each of these products is equal to $1$ for only finitely many $t$. There are finitely many products, so all of them are different from $1$ for some $t$, and $a_i=a_i(t)$ is a solution.

It remains to find $h_1,\dots,h_m$ with {eq}`eq-matrices-transversality`. The function $\det(h_i)\,\phi_i^e\mu u_{i'}^{e'}$ is a polynomial in the entries of $h_1,\dots,h_m$ with rational coefficients. We show that it is not the zero polynomial, for each of the finitely many choices of $\mu$, $i$, $i'$, $e$, $e'$ in {eq}`eq-matrices-transversality`. Then the product of all these polynomials and of all $\det(h_i)$ is not the zero polynomial, and by {prf:ref}`lem-polynomial-vanishing-grid` it has a nonzero value at some rational matrices $h_1,\dots,h_m$, as required. We have to find invertible matrices for which $\phi_i^e\mu u_{i'}^{e'}\neq0$.

- (i) Let $i\neq i'$. Let $h_i$ be the identity matrix, and choose $h_{i'}$ with the column $u_{i'}^{e'}=\mu^{-1}u_i^e$. Then $\phi_i^e\mu u_{i'}^{e'}=\phi_i^eu_i^e=1$.
- (ii) Let $i=i'$ and $e=e'$. Choose a column $u\neq0$. Then $\mu u\neq0$, and there is a row $\phi$ with $\phi u\neq0$ and $\phi\mu u\neq0$, since a vector space is not the union of two proper subspaces. After multiplication by a number we have $\phi u=1$. Let $h_i$ have the column $u_i^e=u$, and let its other two columns be a basis of the kernel of $\phi$. Then $\phi_i^e=\phi$.
- (iii) Let $i=i'$ and $e'=-e$. Then $\mu\neq1$, so $\mu\in E$ is not a multiple of the identity matrix. Hence not every vector is an eigenvector of $\mu$, and there is a column $u$ such that $u$ and $\mu u$ are linearly independent. Choose $h_i$ with $u_i^{-e}=u$ and $u_i^e=\mu u$. Then $\phi_i^e\mu u_i^{-e}=\phi_i^eu_i^e=1$.
:::

For $1\leq i,j\leq3$ with $i\neq j$ let $E_{ij}\in\operatorname{SL}_3(\mathbb{Z})$ be the matrix with the entries $1$ on the diagonal, the entry $1$ in row $i$ and column $j$, and $0$ elsewhere. These six matrices generate $\operatorname{SL}_3(\mathbb{Z})$.

:::{prf:proposition} Finite quotients with a spectral gap
:label: prop-finite-quotients-with-spectral-gap

Let $S=\{E_{ij}:1\leq i,j\leq3,\ i\neq j\}$ be the set of the six elementary matrices in $\operatorname{SL}_3(\mathbb{Z})$ with one entry $1$ off the diagonal, let $F$ be a free group with the basis $a_1,\dots,a_m$, where $m\geq1$, and let $L\geq1$. There are a prime $q$ and a homomorphism $\varphi$ from the free product $\operatorname{SL}_3(\mathbb{Z})*F$ to the finite group $Z=\operatorname{SL}_3(\mathbb{Z}/q\mathbb{Z})$ with the following properties.

1. The map $\varphi$ is injective on the set of the elements whose word length for the generating set $S\cup\{a_1,\dots,a_m\}$ is at most $L$.
2. For every map $v\colon Z\to V$ to a complex Hilbert space $V$, with the mean $\overline v=\frac1{|Z|}\sum_{z\in Z}v(z)$,

   $$
   \frac1{|Z|}\sum_{z\in Z}\|v(z)-\overline v\|^2\leq960^2\sum_{s\in S}\frac1{|Z|}\sum_{z\in Z}\|v(\varphi(s)z)-v(z)\|^2 .
   $$
:::

:::{prf:proof}
Let $\Lambda=\operatorname{SL}_3(\mathbb{Z})$, $\Gamma=\Lambda*F$, and let $|\gamma|$ be the word length in $\Gamma$. If $\gamma\neq\gamma'$ have length at most $L$, then $\gamma^{-1}\gamma'\neq1$ has length at most $2L$. So for (1) it is enough that $\varphi(\gamma)\neq1$ for all $\gamma\neq1$ with $|\gamma|\leq2L$.

Let $E$ be the finite set of all $\lambda\in\Lambda$ with $\lambda\neq1$ and $|\lambda|_S\leq2L$. The only multiple of the identity matrix in $\Lambda$ is the identity matrix, since its factor is a rational number with third power $1$. So {prf:ref}`lem-matrices-without-short-relations` applies to $E$ and $2L$. It gives matrices $a_1',\dots,a_m'\in\operatorname{SL}_3(\mathbb{Q})$. Let $\psi\colon\Gamma\to\operatorname{SL}_3(\mathbb{Q})$ be the homomorphism that is the identity on $\Lambda$ and maps $a_i$ to $a_i'$. Let $\gamma\neq1$ with $|\gamma|\leq2L$, and write it as in {prf:ref}`lem-words-in-a-free-product`(1). By part (2) of that lemma $k\leq2L$ and $\lambda_j\in E\cup\{1\}$ for all $j$. If $k\geq1$, then $\psi(\gamma)\neq1$ by the choice of the matrices $a_i'$. If $k=0$, then $\psi(\gamma)=\lambda_0=\gamma\neq1$.

Let $N\geq1$ be a common denominator of the entries of the matrices $a_i'$ and $(a_i')^{-1}$. Then $\psi(\Gamma)\subseteq\operatorname{SL}_3(\mathbb{Z}[1/N])$. For each of the finitely many $\gamma\neq1$ with $|\gamma|\leq2L$ the matrix $\psi(\gamma)-1$ has an entry $x_\gamma\neq0$ in $\mathbb{Z}[1/N]$. Let $q$ be a prime that divides neither $N$ nor the numerator of any $x_\gamma$. The ring homomorphism $\mathbb{Z}[1/N]\to\mathbb{Z}/q\mathbb{Z}$ gives a homomorphism $\operatorname{SL}_3(\mathbb{Z}[1/N])\to Z$. Let $\varphi$ be its composition with $\psi$. Then $\varphi(\gamma)\neq1$ for these $\gamma$. This proves (1).

The restriction of $\varphi$ to $\Lambda$ is the reduction modulo $q$, so $\varphi(\Lambda)=Z$ by {prf:ref}`thm-reduction-special-linear`(1). Let $V$ be a complex Hilbert space, and let $V^Z$ be the Hilbert space of all maps $v\colon Z\to V$ with $\|v\|^2=\sum_z\|v(z)\|^2$. The formula $(\sigma(\lambda)v)(z)=v(\varphi(\lambda)^{-1}z)$ defines a unitary representation $\sigma$ of the discrete group $\Lambda$ on $V^Z$. Its invariant vectors are the constant maps, because $\varphi(\Lambda)=Z$. Let $v\in V^Z$. The vector $\xi=v-\overline v$ is orthogonal to the constant maps. By {prf:ref}`thm-sl3-property-t` for $n=3$ the pair $(S,1/960)$ is a Kazhdan pair for $\Lambda$. So {prf:ref}`cor-kazhdan-squares` gives

$$
\sum_{z\in Z}\|v(z)-\overline v\|^2\leq960^2\sum_{s\in S}\|\sigma(s)\xi-\xi\|^2=960^2\sum_{s\in S}\sum_{z\in Z}\|v(\varphi(s)^{-1}z)-v(z)\|^2 .
$$

In the last sum we replace $z$ by $\varphi(s)z$ and divide by $|Z|$. This is (2).
:::

The constant $960^2$ does not depend on $m$, $L$, and $q$. So we can first choose the radius and then the quotient. {prf:ref}`prop-finite-models-rooted-chain-kernel` and {prf:ref}`prop-finite-quotients-with-spectral-gap` together give finite models on which every map of small variation is almost invariant, on the average, under the given homeomorphisms.

:::{prf:proposition} Finite models with a spectral gap
:label: prop-expanding-finite-models

Let $P$ be a pseudo-arc, $d$ a metric that defines its topology, $p\in P$, and $N_p$ the rooted-chain kernel at $p$ ({prf:ref}`def-rooted-chain`). For $g,h\in\mathrm{Homeo}(P)$ let $\|g-h\|=\sup_{x\in P}d(g(x),h(x))$. Let $g_1,\dots,g_m\in N_p$ with $m\geq1$, and let $\varepsilon>0$. There are a finite group $Z$, elements $b_1,\dots,b_m\in Z$, and homeomorphisms $n_z\in N_p$ for $z\in Z$ with the following properties.

1. $\|g_in_z-n_{b_iz}\|<\varepsilon$ for all $z\in Z$ and $1\leq i\leq m$.
2. Let $v\colon Z\to V$ be a map to a complex Hilbert space, and let $\omega\geq0$ be such that $\|v(z)-v(z')\|\leq\omega$ for all $z,z'\in Z$ with $\|n_z-n_{z'}\|<\varepsilon$. Then

   $$
   \frac1{|Z|}\sum_{z\in Z}\|v(b_iz)-v(z)\|^2\leq(5000\,\omega)^2\qquad(1\leq i\leq m).
   $$
:::

:::{prf:proof}
Let $R$ be the integer that {prf:ref}`prop-finite-models-rooted-chain-kernel` gives for $g_1,\dots,g_m$ and $\varepsilon$. Let $Z$ and $\varphi$ be as in {prf:ref}`prop-finite-quotients-with-spectral-gap` for $L=R+1$. {prf:ref}`prop-finite-models-rooted-chain-kernel` for $\Lambda=\operatorname{SL}_3(\mathbb{Z})$, with the six generators in $S$, gives the homeomorphisms $n_z$. Put $b_i=\varphi(a_i)$. Then (1) holds, and $\|n_z-n_{\varphi(s)z}\|<\varepsilon$ for $s\in S$ and $z\in Z$.

Let $v$ and $\omega$ be as in (2). Then $\|v(\varphi(s)z)-v(z)\|\leq\omega$ for $s\in S$ and $z\in Z$. By {prf:ref}`prop-finite-quotients-with-spectral-gap`(2) the mean of $\|v(z)-\overline v\|^2$ over $z\in Z$ is at most $6\cdot960^2\,\omega^2$. Since $z\mapsto b_iz$ is a permutation of $Z$, the mean of $\|v(b_iz)-v(z)\|^2\leq2\|v(b_iz)-\overline v\|^2+2\|v(z)-\overline v\|^2$ is at most $24\cdot960^2\,\omega^2=22118400\,\omega^2\leq(5000\,\omega)^2$.
:::

(sec-umf-pseudo-arc-extreme-amenability)=
## Extreme amenability of the point stabilisers

:::{prf:theorem} Extreme amenability of the point stabilisers
:label: thm-point-stabilisers-pseudo-arc-extremely-amenable

Let $P$ be a pseudo-arc and $p\in P$. Let $H_p$ be the group of all $h\in\mathrm{Homeo}(P)$ with $h(p)=p$, and let $N_p$ be the rooted-chain kernel, the group of all $h\in\mathrm{Homeo}(P)$ with $h(D)=D$ for every subcontinuum $D$ of $P$ that contains $p$. With the topology of $\mathrm{Homeo}(P)$ both groups are extremely amenable.
:::

:::{prf:proof}
Let $d$ be a metric that defines the topology of $P$.

*The group $N_p$.* Let $X$ be an $N_p$-flow, and let $x_0\in X$. For a continuous function $f\colon X\to\mathbb{R}$ and $\varepsilon>0$ put

$$
\omega_f(\varepsilon)=\sup\{|f(ux)-f(x)|:x\in X,\ u\in N_p,\ \|u-\mathrm{id}\|<\varepsilon\}.
$$

Then $\omega_f(\varepsilon)\to0$ as $\varepsilon\to0$. Indeed, let $\kappa>0$. The function $(u,x)\mapsto f(ux)-f(x)$ is continuous on $N_p\times X$ and vanishes on $\{\mathrm{id}\}\times X$. So every $x\in X$ has a neighbourhood on which $|f(u\,\cdot)-f|<\kappa$ for all $u$ in a neighbourhood of $\mathrm{id}$, and finitely many of these neighbourhoods of points cover $X$.

Let $g_1,\dots,g_m\in N_p$, let $f_1,\dots,f_r\colon X\to\mathbb{R}$ be continuous, and let $\kappa>0$, where $m,r\geq1$. We claim that there is $x\in X$ with

$$
|f_l(g_ix)-f_l(x)|\leq\kappa\qquad(1\leq i\leq m,\ 1\leq l\leq r).
$$ (eq-almost-fixed-point)

Choose $\varepsilon>0$ such that $\omega=\sqrt r\,\max_l\omega_{f_l}(\varepsilon)$ satisfies $5001\sqrt m\,\omega\leq\kappa$. Take $Z$, $b_1,\dots,b_m$, and $(n_z)_{z\in Z}$ from {prf:ref}`prop-expanding-finite-models` for $g_1,\dots,g_m$ and $\varepsilon$, and define $v\colon Z\to\mathbb{C}^r$ by $v(z)=(f_1(n_zx_0),\dots,f_r(n_zx_0))$. If $\|n_z-n_{z'}\|<\varepsilon$, then $u=n_{z'}n_z^{-1}\in N_p$ satisfies $\|u-\mathrm{id}\|=\|n_{z'}-n_z\|<\varepsilon$ and $n_{z'}x_0=u(n_zx_0)$, so $\|v(z')-v(z)\|\leq\omega$. By {prf:ref}`prop-expanding-finite-models`(2)

$$
\frac1{|Z|}\sum_{z\in Z}\sum_{i=1}^m\|v(b_iz)-v(z)\|^2\leq m\,(5000\,\omega)^2 .
$$

So there is $z\in Z$ with $\|v(b_iz)-v(z)\|\leq5000\sqrt m\,\omega$ for all $i$. Put $x=n_zx_0$. By part (1) of that proposition and the same argument as before, $|f_l(g_in_zx_0)-f_l(n_{b_iz}x_0)|\leq\omega$. Hence $|f_l(g_ix)-f_l(x)|\leq\omega+5000\sqrt m\,\omega\leq\kappa$, which is {eq}`eq-almost-fixed-point`.

For given $g_i$, $f_l$, and $\kappa$ the set of all $x\in X$ with {eq}`eq-almost-fixed-point` is closed and nonempty. The intersection of finitely many of these sets contains another one of them. By compactness there is a point $x$ that belongs to all of them. So $f(gx)=f(x)$ for every $g\in N_p$ and every continuous function $f\colon X\to\mathbb{R}$. Continuous functions separate the points of $X$ ({prf:ref}`thm-compact-normal` and {prf:ref}`thm-urysohn-lemma`), so $gx=x$ for every $g\in N_p$.

*The group $H_p$.* Let $X$ be an $H_p$-flow. The set $X'$ of the points that are fixed by $N_p$ is closed, and it is nonempty by the first part. It is invariant under $H_p$ because $N_p$ is a normal subgroup of $H_p$. The action of $H_p$ on $X'$ induces an action of $H_p/N_p$. This action is continuous, since the map $H_p\times X'\to(H_p/N_p)\times X'$ is open and surjective. By {prf:ref}`thm-rooted-chain-action`(1) the group $H_p/N_p$ is isomorphic to $\mathrm{Homeo}_+(I)$ as a topological group, so it is extremely amenable by {prf:ref}`thm-pestov-ea`. Hence it has a fixed point in $X'$. This point is fixed by $H_p$.
:::

(sec-umf-pseudo-arc-universal-minimal-flow)=
## The universal minimal flow

:::{prf:theorem} The universal minimal flow
:label: thm-umf-homeomorphism-group-pseudo-arc

Let $P$ be a pseudo-arc. With the action $(g,x)\mapsto g(x)$ the space $P$ is the universal minimal flow of the topological group $\mathrm{Homeo}(P)$. In particular the universal minimal flow of $\mathrm{Homeo}(P)$ is metrizable.
:::

:::{prf:proof}
Let $G=\mathrm{Homeo}(P)$. The action on $P$ is continuous, and it is transitive by {prf:ref}`thm-pseudo-arc-homogeneous`(1). So $P$ is a minimal $G$-flow.

Let $Y$ be a minimal $G$-flow, and let $p\in P$. By {prf:ref}`thm-point-stabilisers-pseudo-arc-extremely-amenable` the group $H_p$ has a fixed point $y$ in $Y$. If $g,g'\in G$ satisfy $g(p)=g'(p)$, then $g^{-1}g'\in H_p$ and so $gy=g'y$. Since $G$ acts transitively on $P$, we can define a map $\psi\colon P\to Y$ by $\psi(g(p))=gy$. We have $\psi(gx)=g\psi(x)$ for $g\in G$ and $x\in P$. If $V\subseteq Y$ is open, the set $\{g\in G:gy\in V\}$ is open in $G$, and $\psi^{-1}(V)$ is its image under the map $g\mapsto g(p)$. This map is open by {prf:ref}`prop-open-evaluation-pseudo-arc`, so $\psi^{-1}(V)$ is open and $\psi$ is continuous. The image of $\psi$ is a nonempty closed invariant subset of the minimal flow $Y$, hence it is $Y$. So $Y$ is a factor of $P$, and $P$ is universal. By {prf:ref}`thm-ellis` every universal minimal flow of $G$ is isomorphic to $P$.
:::

:::{prf:corollary} All minimal flows
:label: cor-minimal-flows-homeomorphism-group-pseudo-arc

Let $P$ be a pseudo-arc, $G=\mathrm{Homeo}(P)$, $p\in P$, and $H_p=\{h\in G:h(p)=p\}$.

1. If $K$ is a closed subgroup of $G$ with $H_p\subseteq K$, then $K=H_p$ or $K=G$.
2. Every minimal $G$-flow with more than one point is isomorphic to $P$ with the action $(g,x)\mapsto g(x)$.
3. Every $G$-flow without a fixed point contains a subflow that is isomorphic to $P$.
:::

:::{prf:proof}
(1) Let $K\neq H_p$. The set $Kp=\{k(p):k\in K\}$ contains a point $q\neq p$. If $V$ is a nonempty open subset of $P$, then {prf:ref}`lem-pseudo-arc-compression`, applied to the point $p$ and the compact set $\{q\}$, gives $h\in H_p$ with $h(q)\in V$. As $h(q)\in Kp$, the set $Kp$ is dense in $P$. It is also closed. Indeed, if $g\in G\setminus K$, then $g(p)\notin Kp$, since $g(p)=k(p)$ would give $g\in kH_p\subseteq K$. So the complement of $Kp$ is the image of the open set $G\setminus K$ under the map $g\mapsto g(p)$, which is open by {prf:ref}`prop-open-evaluation-pseudo-arc`. Hence $Kp=P$. For every $g\in G$ there is $k\in K$ with $g(p)=k(p)$, and then $g\in kH_p\subseteq K$.

(2) Let $Y$ be a minimal $G$-flow with more than one point. By {prf:ref}`thm-umf-homeomorphism-group-pseudo-arc` there is a surjective $G$-map $\psi\colon P\to Y$. The stabiliser $K=\{g\in G:g\psi(p)=\psi(p)\}$ is closed and contains $H_p$. If $K=G$, then $\{\psi(p)\}$ is a subflow of $Y$, hence equal to $Y$, which is excluded. So $K=H_p$ by (1). If $\psi(g(p))=\psi(g'(p))$, then $g^{-1}g'\in K=H_p$ and $g(p)=g'(p)$. As $G$ acts transitively on $P$, the map $\psi$ is injective. So it is an isomorphism of flows.

(3) By {prf:ref}`prop-minimal-subflow` a $G$-flow contains a minimal subflow. If the flow has no fixed point, this subflow has more than one point, and (2) applies.
:::

(sec-umf-pseudo-arc-furstenberg-boundary)=
## The universal Furstenberg boundary

For a compact space $X$ let $\operatorname{Prob}(X)$ be the set of all regular Borel probability measures on $X$. We regard them as functionals on the space $C(X)$ of continuous functions, with the weak* topology. By {prf:ref}`thm-riesz-markov-kakutani` and {prf:ref}`thm-banach-alaoglu` this is a compact space. If a group $G$ acts on $X$ by homeomorphisms, it acts on $\operatorname{Prob}(X)$ by $(g\mu)(B)=\mu(g^{-1}B)$, so that $\int f\,d(g\mu)=\int f(gx)\,d\mu(x)$. The point mass at $x\in X$ is denoted by $\delta_x$.

:::{prf:definition} Strongly proximal flow, boundary
:label: def-strongly-proximal-flow

Let $G$ be a topological group.

1. A $G$-flow $X$ is *strongly proximal* if for every regular Borel probability measure $\mu$ on $X$ the weak* closure of the set $\{g\mu:g\in G\}$ contains a point mass $\delta_x$ with $x\in X$.
2. A *boundary* of $G$ is a minimal strongly proximal $G$-flow. A *universal Furstenberg boundary* of $G$ is a boundary $B$ of $G$ such that every boundary of $G$ is a factor of $B$.
:::

:::{prf:corollary} The universal Furstenberg boundary
:label: cor-furstenberg-boundary-pseudo-arc

Let $P$ be a pseudo-arc and $G=\mathrm{Homeo}(P)$, which acts on $P$ by $(g,x)\mapsto g(x)$.

1. For every regular Borel probability measure $\mu$ on $P$ and every $y\in P$ the point mass $\delta_y$ belongs to the weak* closure of $\{g\mu:g\in G\}$.
2. The flow $P$ is a universal Furstenberg boundary of $G$, and every universal Furstenberg boundary of $G$ is isomorphic to $P$.
3. There is no $G$-invariant regular Borel probability measure on $P$. So the topological group $G$ is not amenable.
:::

:::{prf:proof}
(1) Let $d$ be a metric that defines the topology of $P$. The space $P$ is uncountable, since it maps onto $I$, and at most countably many points have positive measure. So there is $r\in P$ with $\mu(\{r\})=0$. For $j\geq1$ let $A_j=\{x\in P:d(x,r)\geq1/j\}$ and $V_j=\{x\in P:d(x,y)<1/j\}$. The sets $A_j$ are compact, and $\mu(A_j)\to1$. By {prf:ref}`lem-pseudo-arc-compression` there is $g_j\in G$ with $g_j(A_j)\subseteq V_j$. For a continuous function $f$ on $P$ we get

$$
\Bigl|\int f\,d(g_j\mu)-f(y)\Bigr|\leq\sup_{x\in V_j}|f(x)-f(y)|+2\,\mu(P\setminus A_j)\,\sup_{x\in P}|f(x)|,
$$

and the right side converges to $0$. So $g_j\mu\to\delta_y$.

(2) By (1) the minimal flow $P$ is strongly proximal. Every boundary of $G$ is a minimal flow, so it is a factor of $P$ by {prf:ref}`thm-umf-homeomorphism-group-pseudo-arc`. Let $B$ be another universal Furstenberg boundary. Then $P$ is a factor of $B$, so $B$ has more than one point, and it is isomorphic to $P$ by {prf:ref}`cor-minimal-flows-homeomorphism-group-pseudo-arc`(2).

(3) If $\mu$ is invariant, then $\{g\mu:g\in G\}=\{\mu\}$, so $\mu=\delta_y$ for every $y\in P$ by (1). This is impossible. A topological group is amenable if each of its flows carries an invariant regular Borel probability measure ({prf:ref}`rem-ea-amenable`), so $G$ is not amenable.
:::

By {prf:ref}`thm-point-stabilisers-pseudo-arc-extremely-amenable` the nonamenable group $\mathrm{Homeo}(P)$ has a closed subgroup $H_p$ that is extremely amenable and maximal among the proper closed subgroups. The homogeneous space $\mathrm{Homeo}(P)/H_p$ is the pseudo-arc.

(sec-umf-pseudo-arc-isometries)=
## Isometries of spaces of continuous functions

Let $\mathbb{K}$ be $\mathbb{R}$ or $\mathbb{C}$. For a locally compact Hausdorff space $L$ let $C_0(L,\mathbb{K})$ be the Banach space of the continuous functions $L\to\mathbb{K}$ that vanish at infinity, with the supremum norm. Its surjective linear isometries are described in {prf:ref}`thm-isometries-c0`. For the pseudo-arc without a point they form an amenable group.

:::{prf:proposition} Amenability of the isometry group of $C_0(P\setminus\{p\})$
:label: prop-isometry-group-punctured-pseudo-arc-amenable

Let $P$ be a pseudo-arc, $p\in P$, and let $\mathbb{K}$ be $\mathbb{R}$ or $\mathbb{C}$. Let $A$ be the group of all surjective linear isometries of $C_0(P\setminus\{p\},\mathbb{K})$ with the supremum norm.

1. The elements of $A$ are the maps $f\mapsto u\cdot(f\circ h^{-1})$ with $h\in\mathrm{Homeo}(P)$, $h(p)=p$, and a continuous function $u\colon P\setminus\{p\}\to\mathbb{K}$ such that $|u(x)|=1$ for all $x$.
2. With the strong operator topology, the weakest topology for which all maps $A\to C_0(P\setminus\{p\},\mathbb{K})$, $T\mapsto Tf$, with $f\in C_0(P\setminus\{p\},\mathbb{K})$ are continuous, $A$ is an amenable topological group.
:::

:::{prf:proof}
Let $L=P\setminus\{p\}$, $E=C_0(L,\mathbb{K})$, and $H_p=\{h\in\mathrm{Homeo}(P):h(p)=p\}$.

(1) Since $P$ is compact, a set that contains $p$ is a neighbourhood of $p$ in $P$ if and only if it contains the complement of a compact subset of $L$. So $P$ is the one-point compactification of $L$ ({prf:ref}`thm-one-point-compactification`), and every homeomorphism of $L$ extends to a homeomorphism of $P$ that fixes $p$. Conversely every element of $H_p$ restricts to a homeomorphism of $L$. By {prf:ref}`thm-isometries-c0` the elements of $A$ are the maps $f\mapsto u\cdot(f\circ\sigma)$ with a homeomorphism $\sigma\colon L\to L$ and a continuous function $u\colon L\to\mathbb{K}$ of absolute value $1$. Let $h\in H_p$ be the extension of $\sigma^{-1}$. Then $f\circ\sigma=f\circ h^{-1}$ on $L$, and (1) follows.

(2) The strong operator topology is a group topology on $A$: for $S,T,S_0,T_0\in A$ and $f\in E$ we have

$$
\|STf-S_0T_0f\|\leq\|Tf-T_0f\|+\|S(T_0f)-S_0(T_0f)\|
$$

and $\|T^{-1}f-T_0^{-1}f\|=\|T_0g-Tg\|$ with $g=T_0^{-1}f$.
For a continuous function $u\colon L\to\mathbb{K}$ with $|u|=1$ let $M_u\in A$ be the multiplication by $u$, and for $h\in H_p$ let $V_hf=f\circ h^{-1}$. The operators $M_u$ form an abelian subgroup $M$ of $A$, and $V_hM_uV_h^{-1}=M_{u\circ h^{-1}}$. By (1) we have $A=\{M_uV_h:M_u\in M,\ h\in H_p\}$, so $M$ is normal. The map $h\mapsto V_h$ is a homomorphism. It is continuous: a function $f\in E$ extends by $0$ at $p$ to a continuous function on $P$, which is uniformly continuous, so $\|f\circ h^{-1}-f\circ h_0^{-1}\|\to0$ as $h\to h_0$.

Let $X$ be an $A$-flow, and let $\operatorname{Prob}(X)$ be the compact space of the regular Borel probability measures on $X$ with the weak* topology. Let $Q$ be the set of the $M$-invariant measures in $\operatorname{Prob}(X)$. This is a closed subset. It is not empty. Indeed, let $x_0\in X$. By {prf:ref}`thm-amenable-permanence`(1) the abelian group $M$, as a discrete group, has an invariant mean $\mathfrak{m}$ on $\ell^\infty(M)$. For a continuous function $f\colon X\to\mathbb{R}$ let $\Psi(f)$ be the value of $\mathfrak{m}$ at the bounded function $M_u\mapsto f(M_ux_0)$. Then $\Psi$ is a positive linear functional with $\Psi(1)=1$, and $\Psi(f\circ M_{u_0})=\Psi(f)$ for all $M_{u_0}\in M$. By {prf:ref}`thm-riesz-markov-kakutani` it is given by a measure in $Q$.

The set $Q$ is invariant under $A$ because $M$ is normal. The group $H_p$ acts on $Q$ by $h\mu=V_h\mu$. This action is continuous: if $\mu,\mu_0\in Q$, $h,h_0\in H_p$, and $f\colon X\to\mathbb{R}$ is continuous, then

$$
\Bigl|\int f\,d(V_h\mu)-\int f\,d(V_{h_0}\mu_0)\Bigr|\leq\sup_{x\in X}|f(V_hx)-f(V_{h_0}x)|+\Bigl|\int f_0\,d\mu-\int f_0\,d\mu_0\Bigr|
$$

with $f_0(x)=f(V_{h_0}x)$, and the supremum converges to $0$ as $h\to h_0$, since $X$ is compact and the action on $X$ is continuous. So $Q$ is an $H_p$-flow. By {prf:ref}`thm-point-stabilisers-pseudo-arc-extremely-amenable` there is a measure in $Q$ that is fixed by $H_p$. It is invariant under $M$ and under all $V_h$, hence under $A$. So $A$ is amenable.
:::

(sec-umf-pseudo-arc-unitary-representations)=
## Unitary representations and invariant measures

In {prf:ref}`prop-expanding-finite-models`(2) the map $v$ may take its values in any Hilbert space. So the finite models also give information on unitary representations. For the quotient $H_p/N_p$ we need the following result.

:::{prf:lemma} Unitary representations of the increasing homeomorphisms of the interval
:label: lem-unitary-representations-increasing-homeomorphisms

Let $\mathrm{Homeo}_+(I)$ be the group of increasing homeomorphisms of $I=[0,1]$ with the topology of uniform convergence. If $(\sigma,\mathcal{H})$ is a unitary representation of $\mathrm{Homeo}_+(I)$, then $\sigma(g)=1$ for all $g$.
:::

:::{prf:proof}
Let $Q=\mathrm{Homeo}_+(I)$, $\xi\in\mathcal{H}$, and $\varepsilon>0$. We find a vector $\eta$ with $\|\eta-\xi\|\leq\varepsilon$ that is fixed by $Q$. As the vectors that are fixed by $Q$ form a closed set, it follows that $\xi$ is fixed.

There is $\delta>0$ such that $\|\sigma(g)\xi-\xi\|\leq\varepsilon$ for all $g\in Q$ with $\|g-\mathrm{id}\|<\delta$. Choose $n\geq1$ and $0<x^0_1<\dots<x^0_n<1$ such that $x^0_1$, $1-x^0_n$, and all differences $x^0_{i+1}-x^0_i$ are less than $\delta$. Let $Q_0$ be the group of all $g\in Q$ with $g(x^0_i)=x^0_i$ for all $i$. Each $g\in Q_0$ maps the intervals between these points onto themselves, so $\|g-\mathrm{id}\|<\delta$. Let $K$ be the closed convex hull of $\{\sigma(g)\xi:g\in Q_0\}$. It is contained in the closed ball with centre $\xi$ and radius $\varepsilon$, and $\sigma(g)K=K$ for $g\in Q_0$. By {prf:ref}`thm-closed-convex-projection` the set $K$ has a unique element $\eta$ of least norm. So $\sigma(g)\eta=\eta$ for $g\in Q_0$, and $\|\eta-\xi\|\leq\varepsilon$.

Let $T$ be the set of all $x=(x_1,\dots,x_n)$ with $0<x_1<\dots<x_n<1$. The group $Q$ acts transitively on $T$ by $gx=(g(x_1),\dots,g(x_n))$, and $Q_0$ is the stabiliser of $x^0=(x_1^0,\dots,x_n^0)$. So we can define $\eta_x=\sigma(g)\eta$ for $x=gx^0$. Then $\sigma(g)\eta_x=\eta_{gx}$ for all $g\in Q$ and $x\in T$.

We claim that $\eta_x=\eta_y$ if $x_1<y_1<x_2<y_2<\dots<x_n<y_n$. Let $(y^{(j)})_{j\geq1}$ be a sequence in $T$ with $x_i<y^{(j)}_i<y_i$ that converges to $x$. There is $g_j\in Q$ with $g_jx=x$ and $g_jy=y^{(j)}$, since both pairs are interleaved in the same way. So

$$
\langle\eta_x,\eta_{y^{(j)}}\rangle=\langle\sigma(g_j)\eta_x,\sigma(g_j)\eta_y\rangle=\langle\eta_x,\eta_y\rangle .
$$

Let $f_j\in Q$ be the homeomorphism with $f_jx=y^{(j)}$ that is affine between consecutive points of $\{0,x_1,\dots,x_n,1\}$. Then $f_j\to\mathrm{id}$, hence $\eta_{y^{(j)}}=\sigma(f_j)\eta_x\to\eta_x$. We get $\langle\eta_x,\eta_y\rangle=\|\eta_x\|^2$. Since $\|\eta_x\|=\|\eta_y\|=\|\eta\|$, it follows that $\|\eta_x-\eta_y\|^2=0$.

If $x,x'\in T$ are close enough to each other, then $\max\{x_i,x'_i\}<\min\{x_{i+1},x'_{i+1}\}$ for $1\leq i\leq n$, where $x_{n+1}=x'_{n+1}=1$. So there is $y\in T$ with $x_i<y_i<x_{i+1}$ and $x'_i<y_i<x'_{i+1}$ for all $i$, and $\eta_x=\eta_y=\eta_{x'}$ by the claim. Hence the map $x\mapsto\eta_x$ is locally constant on $T$. The set $T$ is convex, so it is connected, and the map is constant. This means that $\sigma(g)\eta=\eta_{gx^0}=\eta_{x^0}=\eta$ for all $g\in Q$.
:::

:::{prf:theorem} Unitary representations
:label: thm-unitary-representations-pseudo-arc-groups

Let $P$ be a pseudo-arc, $p\in P$, and let $\Gamma$ be one of the topological groups $\mathrm{Homeo}(P)$, $H_p=\{h\in\mathrm{Homeo}(P):h(p)=p\}$, and the rooted-chain kernel $N_p$ ({prf:ref}`def-rooted-chain`). If $(\sigma,\mathcal{H})$ is a unitary representation of $\Gamma$, then $\sigma(g)=1$ for all $g\in\Gamma$.
:::

:::{prf:proof}
*The group $N_p$.* Let $(\sigma,\mathcal{H})$ be a unitary representation of $N_p$, and let $g\in N_p$, $\xi\in\mathcal{H}$, and $\kappa>0$. Let $d$ be a metric that defines the topology of $P$. There is $\varepsilon>0$ such that $\|\sigma(u)\xi-\xi\|\leq\kappa$ for all $u\in N_p$ with $\|u-\mathrm{id}\|<\varepsilon$. For $h,k\in N_p$ with $\|h-k\|<\varepsilon$ we have $\|hk^{-1}-\mathrm{id}\|=\|h-k\|<\varepsilon$, and so

$$
\|\sigma(k^{-1})\xi-\sigma(h^{-1})\xi\|=\|\sigma(hk^{-1})\xi-\xi\|\leq\kappa .
$$ (eq-inverse-orbit-map)

Take $Z$, $b=b_1$, and $(n_z)_{z\in Z}$ from {prf:ref}`prop-expanding-finite-models` for $m=1$, $g_1=g$, and $\varepsilon$, and put $v(z)=\sigma(n_z^{-1})\xi$. By {eq}`eq-inverse-orbit-map` the assumption of {prf:ref}`prop-expanding-finite-models`(2) holds with $\omega=\kappa$. So there is $z\in Z$ with $\|v(bz)-v(z)\|\leq5000\,\kappa$. Since $\|gn_z-n_{bz}\|<\varepsilon$, {eq}`eq-inverse-orbit-map` also gives $\|\sigma(n_z^{-1}g^{-1})\xi-v(bz)\|\leq\kappa$. Hence

$$
\|\sigma(g^{-1})\xi-\xi\|=\|\sigma(n_z^{-1}g^{-1})\xi-\sigma(n_z^{-1})\xi\|\leq5001\,\kappa .
$$

As $\kappa$, $\xi$, and $g$ are arbitrary, $\sigma$ is trivial.

*The group $H_p$.* Let $(\sigma,\mathcal{H})$ be a unitary representation of $H_p$. By the first part $\sigma$ is trivial on $N_p$, so it induces a unitary representation of the topological group $H_p/N_p$ ({prf:ref}`prop-quotient-groups`). By {prf:ref}`thm-rooted-chain-action`(1) this group is isomorphic to $\mathrm{Homeo}_+(I)$, and {prf:ref}`lem-unitary-representations-increasing-homeomorphisms` applies.

*The group $G=\mathrm{Homeo}(P)$.* Let $K$ be the kernel of a unitary representation of $G$. This is a closed normal subgroup of $G$, and $H_p\subseteq K$ by the second part. By {prf:ref}`cor-minimal-flows-homeomorphism-group-pseudo-arc`(1) we have $K=H_p$ or $K=G$. By {prf:ref}`thm-rooted-chain-kernel-orbits`(2) the point $p$ is the only point of $P$ that is fixed by $H_p$. By homogeneity there is $g\in G$ with $g(p)\neq p$, and $gH_pg^{-1}$ fixes $g(p)$. So $H_p$ is not normal in $G$, and $K=G$.
:::

:::{prf:corollary} Invariant measures, homomorphisms, and open subgroups
:label: cor-invariant-measures-pseudo-arc-groups

Let $P$ be a pseudo-arc, $p\in P$, and let $\Gamma$ be one of the topological groups $\mathrm{Homeo}(P)$, $H_p=\{h\in\mathrm{Homeo}(P):h(p)=p\}$, and the rooted-chain kernel $N_p$ ({prf:ref}`def-rooted-chain`).

1. Let $X$ be a $\Gamma$-flow and $\mu$ a $\Gamma$-invariant regular Borel probability measure on $X$. Then the closed set $\{x\in X:gx=x\text{ for all }g\in\Gamma\}$ has measure $1$.
2. The point mass at $p$ is the only $N_p$-invariant regular Borel probability measure on $P$.
3. Every continuous homomorphism from $\Gamma$ to a locally compact Hausdorff group is trivial.
4. The only open subgroup of $\Gamma$ is $\Gamma$ itself.
:::

:::{prf:proof}
(1) Let $\mathcal{H}$ be the closure in $L^2(\mu)$ of the image of the space $C(X)$ of continuous functions $X\to\mathbb{C}$. For $g\in\Gamma$ and $f\in C(X)$ let $(\sigma(g)f)(x)=f(g^{-1}x)$. As $\mu$ is invariant, $\sigma(g)$ extends to a unitary operator of $\mathcal{H}$, and $\sigma$ is a homomorphism. For $f\in C(X)$ the norm of $\sigma(g)f-f$ is at most $\sup_{x\in X}|f(g^{-1}x)-f(x)|$, and this converges to $0$ as $g$ converges to the identity, since $X$ is compact. As $C(X)$ has dense image in $\mathcal{H}$ and the operators $\sigma(g)$ are isometries, $\sigma$ is a unitary representation. It is trivial by {prf:ref}`thm-unitary-representations-pseudo-arc-groups`. So for $g\in\Gamma$ and $f\in C(X)$ the set $O_{g,f}=\{x\in X:f(g^{-1}x)\neq f(x)\}$ has measure $0$. It is open. Continuous functions separate the points of $X$, so the union $O$ of all sets $O_{g,f}$ is the complement of the set of fixed points. Every compact subset of $O$ is covered by finitely many sets $O_{g,f}$ and has measure $0$. As $\mu$ is regular, $\mu(O)=0$.

(2) By {prf:ref}`thm-rooted-chain-kernel-orbits`(2) the point $p$ is the only fixed point of $N_p$ in $P$. So (1) gives the claim.

(3) Let $\alpha\colon\Gamma\to K$ be a continuous homomorphism to a locally compact Hausdorff group $K$ with a left Haar measure $\nu$ ({prf:ref}`thm-existence-of-haar-measure`). Let $\mathcal{H}$ be the closure in $L^2(\nu)$ of the image of the space $C_c(K)$ of continuous functions $K\to\mathbb{C}$ with compact support, and for $k\in K$ let $(\lambda(k)f)(x)=f(k^{-1}x)$. This defines unitary operators of $\mathcal{H}$ and a homomorphism $\lambda$. To see that $\lambda$ is continuous, let $f\in C_c(K)$ have support $A$, and let $B$ be a compact neighbourhood of the identity $e$. For $k\in B$ the function $\lambda(k)f-f$ is $0$ outside the compact set $BA$. The function $(k,x)\mapsto f(k^{-1}x)-f(x)$ is continuous and vanishes on $\{e\}\times BA$, so it converges to $0$ uniformly on $BA$ as $k\to e$. Hence $\|\lambda(k)f-f\|\to0$ in $L^2(\nu)$. As in (1) it follows that $\lambda$ is a unitary representation. So $\lambda\circ\alpha$ is a unitary representation of $\Gamma$, and it is trivial by {prf:ref}`thm-unitary-representations-pseudo-arc-groups`. Suppose that $k=\alpha(g)\neq e$. Choose an open neighbourhood $W$ of $e$ with $W\cap kW=\emptyset$ and a continuous function $f\geq0$ with compact support in $W$ and $f(e)=1$ ({prf:ref}`thm-urysohn-locally-compact`). Then $f$ and $\lambda(k)f$ are never both different from $0$ at the same point, so $\|\lambda(k)f-f\|^2=2\int f^2\,d\nu>0$ by {prf:ref}`prop-haar-measure-properties`(1). This is a contradiction.

(4) Let $U$ be an open subgroup of $\Gamma$. The group $\Gamma$ acts on the Hilbert space $\ell^2(\Gamma/U)$ by permutations of the basis vectors $\delta_{xU}$, where $\sigma(g)\delta_{xU}=\delta_{gxU}$. The vector $\delta_{xU}$ is fixed by the open subgroup $xUx^{-1}$. So the maps $g\mapsto\sigma(g)\zeta$ are continuous for all $\zeta$ in a dense subspace, hence for all $\zeta$, and $\sigma$ is a unitary representation. It is trivial by {prf:ref}`thm-unitary-representations-pseudo-arc-groups`, so $gU=U$ for all $g\in\Gamma$.
:::

An amenable topological group with the property in item (1) is extremely amenable, since each of its flows carries an invariant measure. For $\mathrm{Homeo}(P)$, which is not amenable, item (1) says that a flow carries an invariant measure only if it has a fixed point.

(sec-umf-pseudo-arc-roelcke)=
## Failure of Roelcke precompactness

The unitary group of a Hilbert space and the group of all permutations of a set are Roelcke precompact ({prf:ref}`ex-roelcke-precompact`), and so is $\mathrm{Homeo}_+(I)$. We show that $\mathrm{Homeo}(P)$, $H_p$, and $N_p$ are not. The next lemma lets us pass from $H_p$ to $N_p$.

:::{prf:lemma} Extensions of Roelcke precompact groups
:label: lem-extensions-of-roelcke-precompact-groups

1. Let $K$ be a Hausdorff topological group and $N$ a closed normal subgroup of $K$. If $N$ and $K/N$ are Roelcke precompact, then $K$ is Roelcke precompact.
2. The group $\mathrm{Homeo}_+(I)$ of increasing homeomorphisms of $I=[0,1]$, with the topology of uniform convergence, is Roelcke precompact.
:::

:::{prf:proof}
(1) Let $U$ be a neighbourhood of the identity in $K$. Choose a neighbourhood $V$ of the identity with $VV\subseteq U$. The image of $V$ in $K/N$ is a neighbourhood of the identity ({prf:ref}`prop-quotient-groups`), so there is a finite set $F_2\subseteq K$ with $K=VF_2VN=VF_2NV$. The set $V'=V\cap\bigcap_{f\in F_2}f^{-1}Vf$ is a neighbourhood of the identity. So there is a finite set $F_1\subseteq N$ with $N=(N\cap V')F_1(N\cap V')$. Let $k\in K$. We can write $k=v_1fnv_2$ with $v_1,v_2\in V$, $f\in F_2$, and $n\in N$, and $n=w_1f'w_2$ with $w_1,w_2\in V'$ and $f'\in F_1$. Then $fw_1f^{-1}\in V$ and

$$
k=v_1(fw_1f^{-1})\,ff'\,w_2v_2\in VV\,ff'\,VV\subseteq U\,(F_2F_1)\,U .
$$

(2) Let $Q=\mathrm{Homeo}_+(I)$, and let $U$ be a neighbourhood of the identity in $Q$. There is $n\geq2$ such that $U$ contains the group $Q_0$ of all $g\in Q$ with $g(i/n)=i/n$ for $0\leq i\leq n$. For $g\in Q$ consider the function that assigns to each pair $(i,j)$ with $0\leq i,j\leq n$ one of the signs $<$, $=$, $>$, according to the relation between $i/n$ and $g^{-1}(j/n)$. There are only finitely many such functions. Suppose that $g,g'\in Q$ have the same function. Then the map with $i/n\mapsto i/n$ and $g^{-1}(j/n)\mapsto g'^{-1}(j/n)$ is a well defined increasing bijection between two finite sets that contain $0$ and $1$. So it extends to some $b\in Q$. We have $b\in Q_0$, and $a=g'bg^{-1}$ belongs to $Q_0$ as well, since $b(g^{-1}(j/n))=g'^{-1}(j/n)$. Hence $g'=agb^{-1}\in Q_0gQ_0$. So $Q$ is the union of finitely many sets $Q_0gQ_0\subseteq UgU$.
:::

:::{prf:proposition} Failure of Roelcke precompactness
:label: prop-pseudo-arc-groups-not-roelcke-precompact

Let $P$ be a pseudo-arc and $p\in P$. None of the topological groups $\mathrm{Homeo}(P)$, $H_p=\{h\in\mathrm{Homeo}(P):h(p)=p\}$, and the rooted-chain kernel $N_p$ ({prf:ref}`def-rooted-chain`) is Roelcke precompact. Moreover, no continuous homomorphism from a Roelcke precompact group to one of these groups has a dense image.
:::

:::{prf:proof}
Let $G=\mathrm{Homeo}(P)$. By {prf:ref}`lem-controlling-interval-map` there is a continuous surjection $\pi\colon P\to I$ with $\pi(p)=0$. Let $\gamma=(\gamma^1,\gamma^2)\colon\mathbb{R}\to I^2$ be a continuous map with period $1$ and $\gamma(0)=(0,0)$ that induces a homeomorphism from $\mathbb{R}/\mathbb{Z}$ onto the boundary of the square $I^2$. Both functions $\gamma^1$ and $\gamma^2$ map $[0,1]$ onto $I$. Since the inverse of the homeomorphism is uniformly continuous, there is $\delta>0$ such that for $s,t\in\mathbb{R}$

$$
\max_{i=1,2}|\gamma^i(s)-\gamma^i(t)|<\delta\ \Longrightarrow\ |s-t-N|<\tfrac14\text{ for some }N\in\mathbb{Z}.
$$ (eq-winding-separation)

For $n\geq1$ and $i=1,2$ the function $F_n^i(x)=\gamma^i(n\pi(x))$ is a continuous surjection from $P$ to $I$ that vanishes at $p$. By {prf:ref}`prop-marked-interval-approximation` there are $a_n^1,a_n^2\in H_p$ with $\|\pi\circ a_n^i-F_n^i\|<\delta/4$. Put $k_n=a_n^2(a_n^1)^{-1}\in H_p$. Let $U$ be the set of all $u\in G$ with $\|\pi\circ u-\pi\|<\delta/4$. This is a neighbourhood of the identity in $G$. We claim that

$$
k_m\notin Uk_nU\qquad\text{for all }m,n\geq1\text{ with }m\neq n .
$$ (eq-roelcke-separated)

Let $k_m=uk_nv$ with $u,v\in U$, and put $h=(a_n^1)^{-1}v\,a_m^1\in G$. Then $a_n^1h=v\,a_m^1$ and $a_m^2=u\,a_n^2h$. Consecutive functions in each of the two sequences

$$
F_m^1,\ \pi a_m^1,\ \pi va_m^1=\pi a_n^1h,\ F_n^1h\qquad\text{and}\qquad F_m^2,\ \pi a_m^2=\pi ua_n^2h,\ \pi a_n^2h,\ F_n^2h
$$

have distance less than $\delta/4$. So $|\gamma^i(m\pi(x))-\gamma^i(n\pi(h(x)))|<\delta$ for $i=1,2$ and all $x\in P$. By {eq}`eq-winding-separation` the continuous function $x\mapsto m\pi(x)-n\pi(h(x))$ has at each point a distance less than $1/4$ from some integer. This integer is a locally constant function of $x$. As $P$ is connected, there is $N\in\mathbb{Z}$ with $|m\pi(x)-n\pi(h(x))-N|<1/4$ for all $x\in P$. At a point $x$ with $\pi(x)=0$ we get $-N>-1/4$, because $n\pi(h(x))\geq0$. At a point $x$ with $\pi(h(x))=0$ we get $-N<1/4$. So $N=0$. At points with $\pi(x)=1$ and with $\pi(h(x))=1$ we get in the same way $m-n<1/4$ and $m-n>-1/4$. So $m=n$.

Let $\Gamma$ be $G$ or $H_p$, and suppose that $\Gamma$ is Roelcke precompact. Choose a neighbourhood $W$ of the identity in $\Gamma$ with $W=W^{-1}$ and $WW\subseteq U$. There is a finite set $F\subseteq\Gamma$ with $\Gamma=WFW$. So there are $m\neq n$ and $f\in F$ with $k_m,k_n\in WfW$. Then $k_m\in WWk_nWW\subseteq Uk_nU$, which contradicts {eq}`eq-roelcke-separated`.

Suppose that $N_p$ is Roelcke precompact. By {prf:ref}`thm-rooted-chain-action`(1) the group $H_p/N_p$ is isomorphic to $\mathrm{Homeo}_+(I)$, which is Roelcke precompact by {prf:ref}`lem-extensions-of-roelcke-precompact-groups`(2). So $H_p$ is Roelcke precompact by {prf:ref}`lem-extensions-of-roelcke-precompact-groups`(1), a contradiction.

Finally let $\Gamma$ be one of the three groups, and let $\alpha\colon K\to\Gamma$ be a continuous homomorphism with dense image from a Roelcke precompact group $K$. Let $U$ be a neighbourhood of the identity in $\Gamma$, and choose a neighbourhood $V$ of the identity with $V=V^{-1}$ and $VV\subseteq U$. There is a finite set $E\subseteq K$ with $K=\alpha^{-1}(V)\,E\,\alpha^{-1}(V)$, so $\alpha(K)\subseteq V\alpha(E)V$. Let $g\in\Gamma$. The neighbourhood $Vg$ of $g$ meets $\alpha(K)$, so $g\in V\alpha(K)\subseteq VV\alpha(E)V\subseteq U\alpha(E)U$. So $\Gamma$ is Roelcke precompact, which contradicts the first assertion.
:::

(sec-umf-pseudo-arc-walks)=
## An approximate Ramsey theorem for walks

Extreme amenability of $H_p$ has a finite combinatorial consequence. It concerns walks that begin at the first point of a finite interval of integers and visit all of its points. Such a walk describes the order in which a fine chain of open sets of $P$ passes through a coarser one.

:::{prf:definition} Walks onto an interval of integers
:label: def-walk-onto-an-interval

Let $n\geq k\geq1$ be integers. A *walk* from $\{1,\dots,n\}$ onto $\{1,\dots,k\}$ is a surjective map $w\colon\{1,\dots,n\}\to\{1,\dots,k\}$ with $w(1)=1$ and $|w(j+1)-w(j)|\leq1$ for $1\leq j<n$. The set of these walks is denoted by $\mathcal{W}(n,k)$.
:::

If $e\in\mathcal{W}(n,l)$ and $s\in\mathcal{W}(l,k)$, then $s\circ e\in\mathcal{W}(n,k)$.

:::{prf:theorem} Approximate Ramsey theorem for walks
:label: thm-approximate-ramsey-walks

Let $l\geq k\geq1$ and $c\geq1$ be integers. There is $n_0\geq l$ such that for every $n\geq n_0$ and every map $\chi\colon\mathcal{W}(n,k)\to\{1,\dots,c\}$ there are a walk $t\in\mathcal{W}(n,l)$ and $i\in\{1,\dots,c\}$ with the following property. For every $s\in\mathcal{W}(l,k)$ there is $w\in\mathcal{W}(n,k)$ with

$$
\chi(w)=i\qquad\text{and}\qquad|w(j)-s(t(j))|\leq1\quad\text{for }1\leq j\leq n .
$$
:::

:::{prf:proof}
We call a map $\chi\colon\mathcal{W}(n,k)\to\{1,\dots,c\}$ good if $t$ and $i$ as in the statement exist.

*Step 1: one $n$ is enough.* Suppose that all maps $\mathcal{W}(n,k)\to\{1,\dots,c\}$ are good, where $n\geq l$, and let $n'\geq n$ and $\chi'\colon\mathcal{W}(n',k)\to\{1,\dots,c\}$. Choose $e\in\mathcal{W}(n',n)$, and let $\chi(w)=\chi'(w\circ e)$ for $w\in\mathcal{W}(n,k)$. If $t$ and $i$ show that $\chi$ is good, then $t\circ e$ and $i$ show that $\chi'$ is good: for $s\in\mathcal{W}(l,k)$ we take $w$ for $\chi$ and use $w\circ e$ for $\chi'$.

Suppose now that the theorem is false. Then for every $n\geq l$ there is a map $\chi_n\colon\mathcal{W}(n,k)\to\{1,\dots,c\}$ that is not good.

*Step 2: colouring homeomorphisms.* Let $P$ be a pseudo-arc with a metric $d$, let $p\in P$, and let $\pi\colon P\to I$ be a continuous surjection with $\pi(p)=0$ ({prf:ref}`lem-controlling-interval-map`). For $r\geq1$ let $(C_1^r,\dots,C_{n_r}^r)$ be a taut chain with union $P$ whose links have diameter less than $1/r$ and whose first link contains $p$ ({prf:ref}`lem-fine-marked-chains`). Choose $x_j^r\in C_j^r$ with $x_1^r=p$. Consecutive links of a chain intersect, so $d(x_j^r,x_{j+1}^r)<2/r$, and the diameter of $P$ is at most $n_r/r$. Hence $n_r\to\infty$.

For $j\geq1$ and $u\in I$ let $\lceil u\rceil_j$ be the least element $a$ of $\{1,\dots,j\}$ with $u\leq a/j$. So $u\in[(a-1)/j,a/j]$ for $a=\lceil u\rceil_j$, and $|\lceil u\rceil_j-\lceil u'\rceil_j|\leq1$ if $|u-u'|\leq1/j$. Let $f\colon P\to I$ be a continuous surjection with $f(p)=0$, and let $j\geq1$. We claim that for all sufficiently large $r$ the map

$$
\{1,\dots,n_r\}\to\{1,\dots,j\},\qquad a\mapsto\lceil f(x_a^r)\rceil_j ,
$$

is a walk in $\mathcal{W}(n_r,j)$. It takes the value $1$ at $a=1$, since $f(p)=0$. By uniform continuity of $f$ consecutive values of $f(x_a^r)$ differ by at most $1/j$ if $r$ is large, so consecutive values of the map differ by at most $1$. Let $x\in P$ with $f(x)=1$. Every point of $P$ has distance less than $1/r$ from some $x_a^r$. So for large $r$ there is $a$ with $f(x_a^r)>1-1/j$, and the map takes the value $j$. As its steps are at most $1$, it is surjective. We write $w_r(f)$ for this walk in the case $j=k$.

Let $\mathcal{U}$ be an ultrafilter on the set of positive integers that contains all cofinite sets ({prf:ref}`lem-ultrafilter-lemma`). For $h\in H_p$ let $\overline\chi(h)$ be the unique $i\in\{1,\dots,c\}$ such that $\chi_{n_r}(w_r(\pi\circ h))=i$ for $\mathcal{U}$-almost all $r$. This makes sense because $n_r\geq l$ and $w_r(\pi\circ h)\in\mathcal{W}(n_r,k)$ for all large $r$.

*Step 3: a fixed point.* Let $X$ be the set of all maps $\zeta=(\zeta_1,\dots,\zeta_c)\colon H_p\to[0,1]^c$ with $|\zeta_i(h)-\zeta_i(h')|\leq\|h-h'\|$ for all $h,h'\in H_p$ and $1\leq i\leq c$. With the topology of pointwise convergence $X$ is a closed subspace of a product of compact spaces, so it is compact. The formula $(g\zeta)(h)=\zeta(hg)$ defines an action of $H_p$ on $X$, because $\|hg-h'g\|=\|h-h'\|$. The action is continuous: for $h,g,g_0\in H_p$ and $\zeta,\zeta^0\in X$ we have

$$
|\zeta_i(hg)-\zeta^0_i(hg_0)|\leq\|hg-hg_0\|+|\zeta_i(hg_0)-\zeta_i^0(hg_0)| ,
$$

and $hg\to hg_0$ as $g\to g_0$. So $X$ is an $H_p$-flow. Let $\zeta^0\in X$ be given by

$$
\zeta^0_i(h)=\min\bigl\{1,\ \inf\{\|h-h'\|:h'\in H_p,\ \overline\chi(h')=i\}\bigr\},
$$

where the infimum of the empty set is $\infty$. By {prf:ref}`thm-point-stabilisers-pseudo-arc-extremely-amenable` the closure of the orbit of $\zeta^0$ contains a fixed point $\zeta$. It satisfies $\zeta(hg)=\zeta(h)$ for all $g,h\in H_p$, so it is a constant map. For every $h\in H_p$ we have $\zeta^0_{\overline\chi(h)}(h)=0$. So the smallest coordinate of $(g\zeta^0)(h)$ is $0$ for all $g$ and $h$, and the same holds for $\zeta$. Hence there is $i\in\{1,\dots,c\}$ with $\zeta_i(h)=0$ for all $h\in H_p$. Let $B\subseteq H_p$ be a finite set and $0<\varepsilon\leq1$. Since $\zeta$ is in the closure of the orbit, there is $g\in H_p$ with $\zeta_i^0(hg)<\varepsilon$ for all $h\in B$. So for every $h\in B$ there is $h'\in H_p$ with

$$
\overline\chi(h')=i\qquad\text{and}\qquad\|hg-h'\|<\varepsilon .
$$ (eq-walks-common-colour)

The colour $i$ does not depend on $B$ and $\varepsilon$, and $g$ does not depend on $h\in B$.

*Step 4: homeomorphisms for the walks.* For $s\in\mathcal{W}(l,k)$ there is a continuous surjection $\sigma_s\colon I\to I$ with $\sigma_s(0)=0$ and

$$
\sigma_s\Bigl(\Bigl[\frac{a-1}l,\frac al\Bigr]\Bigr)\subseteq\Bigl[\frac{s(a)-1}k,\frac{s(a)}k\Bigr]\qquad(1\leq a\leq l).
$$ (eq-walks-interval-map)

Indeed, for $1\leq a<l$ the intervals on the right for $a$ and for $a+1$ have a common point, since $|s(a+1)-s(a)|\leq1$. We take such a point as the value of $\sigma_s$ at $a/l$, and we put $\sigma_s(0)=0$, which is allowed because $s(1)=1$. There is $a$ with $s(a)=k$, and at the midpoint of $[(a-1)/l,a/l]$ we give $\sigma_s$ the value $1$. Then we let $\sigma_s$ be affine between consecutive chosen points and constant to the right of the last one.

By {prf:ref}`prop-marked-interval-approximation` there is $h_s\in H_p$ with $\|\pi\circ h_s-\sigma_s\circ\pi\|<1/(2k)$. Let $\varepsilon\in(0,1]$ be such that $d(x,y)<\varepsilon$ implies $|\pi(x)-\pi(y)|<1/(2k)$. We apply {eq}`eq-walks-common-colour` to the finite set of all $h_s$ with $s\in\mathcal{W}(l,k)$. It gives $g\in H_p$ and $h'_s\in H_p$ with $\overline\chi(h'_s)=i$ and $\|h_sg-h'_s\|<\varepsilon$. So for all $x\in P$ and $s\in\mathcal{W}(l,k)$

$$
|\pi(h'_s(x))-\sigma_s(\pi(g(x)))|<\frac1k ,
$$ (eq-walks-approximation)

because both $|\pi(h'_s(x))-\pi(h_s(g(x)))|$ and $|\pi(h_s(g(x)))-\sigma_s(\pi(g(x)))|$ are less than $1/(2k)$.

*Step 5: walks.* The set $\mathcal{W}(l,k)$ is finite. By Step 2 and the definition of $\overline\chi$ there is $r$ with $n_r\geq l$ such that the map $t(a)=\lceil\pi(g(x_a^r))\rceil_l$ belongs to $\mathcal{W}(n_r,l)$ and the maps $w_s=w_r(\pi\circ h'_s)$ belong to $\mathcal{W}(n_r,k)$ and satisfy $\chi_{n_r}(w_s)=\overline\chi(h'_s)=i$ for all $s\in\mathcal{W}(l,k)$. Let $1\leq j\leq n_r$, $s\in\mathcal{W}(l,k)$, and $b=s(t(j))$. The number $\pi(g(x_j^r))$ lies in $[(t(j)-1)/l,t(j)/l]$, so $\sigma_s(\pi(g(x_j^r)))\in[(b-1)/k,b/k]$ by {eq}`eq-walks-interval-map`. By {eq}`eq-walks-approximation` the number $y=\pi(h'_s(x_j^r))$ satisfies $(b-2)/k<y<(b+1)/k$. So $b-1\leq\lceil y\rceil_k\leq b+1$, that is, $|w_s(j)-s(t(j))|\leq1$. Hence $t$ and $i$ show that $\chi_{n_r}$ is good. This contradicts the choice of $\chi_{n_r}$.
:::

The proof is indirect and gives no bound for $n_0$. The next example shows that the error $1$ cannot be replaced by $0$.

:::{prf:example} The exact statement for walks fails
:label: ex-walks-no-exact-ramsey-theorem

Let $k\geq3$, $l\geq k+2$, and $n\geq l$. For $w\in\mathcal{W}(n,k)$ let $M$ be the least $j$ with $w(j)=3$, let $\nu(w)$ be the number of all $j<M$ with $w(j)=1$ and $w(j+1)=2$, and let $\chi(w)\in\{0,1\}$ be the residue of $\nu(w)$ modulo $2$. Then for every $t\in\mathcal{W}(n,l)$ there are $s,s'\in\mathcal{W}(l,k)$ with $\chi(s\circ t)\neq\chi(s'\circ t)$.
:::

:::{prf:proof}
Define $s_1,s_2,s_3,s_4\colon\{1,\dots,l\}\to\{1,\dots,k\}$ by $s_i(a)=\min\{a-2,k\}$ for $a\geq4$ and

$$
(s_i(1),s_i(2),s_i(3))=\begin{cases}(1,2,2)&\text{if }i=1,\\(1,1,2)&\text{if }i=2,\\(1,1,1)&\text{if }i=3,\\(1,2,1)&\text{if }i=4.\end{cases}
$$

Since $s_i(4)=2$ and $l-2\geq k$, these maps belong to $\mathcal{W}(l,k)$. Let $t\in\mathcal{W}(n,l)$, and let $M$ be the least $j$ with $t(j)=5$. Then $t(j)\leq4$ for $j<M$. The maps $s_i$ take only the values $1$ and $2$ on $\{1,2,3,4\}$, and $s_i(5)=3$. So $M$ is the least $j$ with $s_i(t(j))=3$, for each $i$.

For $a=1,2,3$ let $u_a$ be the number of $j<M$ with $t(j)=a$ and $t(j+1)=a+1$, and let $d_a$ be the number of $j<M$ with $t(j)=a+1$ and $t(j+1)=a$. As $t$ goes from $t(1)=1$ to $t(M)=5$ in steps of at most $1$, we have $u_a-d_a=1$. A step of $s_i\circ t$ from $1$ to $2$ before $M$ comes from a step of $t$ from $1$ to $2$ for $i=1$, from $2$ to $3$ for $i=2$, and from $3$ to $4$ for $i=3$. For $i=4$ it comes from a step of $t$ from $1$ to $2$, from $3$ to $2$, or from $3$ to $4$. Hence

$$
\nu(s_i\circ t)=u_i\quad(i=1,2,3),\qquad\nu(s_4\circ t)=u_1+d_2+u_3=u_1+u_2+u_3-1 .
$$

If the first three numbers have the same parity, then $u_1+u_2+u_3$ has this parity too, and the fourth number has the other parity. So the four colours $\chi(s_i\circ t)$ are not all equal.
:::

% history

Uspenskij proved in 2000 that the action of a topological group on its universal minimal flow is never $3$-transitive (Theorem 1.1, p. 302 of {cite}`Uspenskij2000`). So the universal minimal flow of the homeomorphism group of a closed connected manifold of dimension at least two is not the manifold. In the same paper he asked whether the universal minimal flow of the homeomorphism group of the pseudo-arc can be identified with the pseudo-arc (Question 1.3, p. 303 of {cite}`Uspenskij2000`). He observed that his argument does not exclude this, because the stabiliser of a point maps the chain of the subcontinua that contain the point onto itself (Remark 2.4, p. 305 of {cite}`Uspenskij2000`). He repeated the question in 2002 (Question 3.7, p. 336 of {cite}`Uspenskij2002`). In 2009 he asked whether the stabiliser of a point of the pseudo-arc is extremely amenable, and noted that a positive answer would also give a positive answer to the first question (Question 1.3, pp. 5–6 of {cite}`Uspenskij2009`). Pestov included the first question in two collections of open questions and in his book on infinite-dimensional groups (Section 5.2, Question 30, p. 219 of {cite}`Pestov2005`; Open Problem 6.7.20 of {cite}`Pestov2006`; Question 24, p. 444 of {cite}`Pestov2007`). Gutman, Tsankov, and Zucker recalled it in 2021, in the form whether this universal minimal flow is metrizable and, in particular, whether it is the pseudo-arc (Section 1, p. 1607 of {cite}`GutmanTsankovZucker2021`). In a preprint of 2026 Boroński and Kwiatkowska still called this a well known open problem. They proved that the universal minimal flow is not metrizable for the homeomorphism groups of the pseudo-solenoids (p. 1 and Theorem 1 of {cite}`BoronskiKwiatkowska2026`). For the universal pseudo-solenoid this is also in a preprint of Iyer (Theorem 2 of {cite}`Iyer2026`).

Solecki noticed that a positive answer to Uspenskij's question would follow from an exact Ramsey theorem for walks, and he showed with a colouring by parity that this theorem is false (Section 1.3, p. 1161, and Theorem 9.3, pp. 1195–1196 of {cite}`Solecki2013`). {prf:ref}`ex-walks-no-exact-ramsey-theorem` uses his colouring. Iyer introduced an approximate Ramsey property for classes of finite structures with epimorphisms and proved that it is equivalent to the extreme amenability of a group of homeomorphisms attached to the class (Definition 6 and Corollary 26 of {cite}`Iyer2026`).

{prf:ref}`thm-point-stabilisers-pseudo-arc-extremely-amenable` and {prf:ref}`thm-umf-homeomorphism-group-pseudo-arc`, which answer both questions of Uspenskij positively, are in a preprint of Codenotti and Lupini posted on Zenodo in 2026 (Theorems A and B of {cite}`CodenottiLupiniMinimal2026`). It has not been refereed. The corollaries on minimal flows, on the Furstenberg boundary, on unitary representations, and on walks, and the results on the isometry group and on Roelcke precompactness are from the same preprint, apart from the additions named here. The proof on this page follows the preprint. It takes the finite quotients from $\operatorname{SL}_3(\mathbb{Z})$, whose spectral gap comes from property (T), where the preprint uses a theorem of Bourgain and Gamburd on the groups $\operatorname{SL}_2$ over prime fields (Lemma 4.1 of {cite}`CodenottiLupiniMinimal2026`). The preprint deduces {prf:ref}`thm-approximate-ramsey-walks` from the theorem of Iyer (Corollary 5.1 of {cite}`CodenottiLupiniMinimal2026`), and here it is deduced directly from extreme amenability. The following statements were added on this page: the case of real scalars in {prf:ref}`prop-isometry-group-punctured-pseudo-arc-amenable`, the assertions on the group $N_p$ and on dense images in $H_p$ in {prf:ref}`prop-pseudo-arc-groups-not-roelcke-precompact`, and, in {prf:ref}`cor-invariant-measures-pseudo-arc-groups`, items (2) and (3) and the cases $H_p$ and $N_p$ of item (4). For $\mathrm{Homeo}(P)$ item (4) goes back to Lewis, who proved in 1984 that for every $\varepsilon>0$ each homeomorphism of the pseudo-arc is a finite product of homeomorphisms that move no point by $\varepsilon$ or more (Theorem 2.1, p. 149 of {cite}`Lewis1984`).

Strongly proximal flows are treated in the lecture notes of Glasner of 1976, where the universal minimal strongly proximal flow of a group is constructed and where it is proved that a group is amenable if and only if this flow is trivial (Section III.1, pp. 30–32, and Theorem III.3.1, pp. 34–36 of {cite}`Glasner1976`). Cabello Sánchez showed in 2010 that the homeomorphism group of the pseudo-arc has no invariant probability measure on the pseudo-arc, and that the isometry group of the space of real continuous functions on the pseudo-arc modulo the constants is not amenable (Example 3.2, pp. 606–607 of {cite}`CabelloSanchez2010`). The space of complex continuous functions that vanish at a point $p$ of the pseudo-arc had attracted attention because its isometry group has dense orbits in the unit sphere. Kawamura and Rambla proved this independently, and it refuted a conjecture of Wood (Main Theorem, p. 2 of {cite}`Kawamura2005`; Corollary 3.5 of {cite}`Rambla2006`). A survey of 2022 states that its isometry group is not amenable either (Section 1.5.5, p. 413 of {cite}`CabelloFerencziRandrianantoanina2022`). {prf:ref}`prop-isometry-group-punctured-pseudo-arc-amenable` shows that it is amenable.

Megrelishvili proved in 2001 that the group of increasing homeomorphisms of the interval has no nontrivial continuous representation by isometries of a reflexive Banach space, and in particular no nontrivial unitary representation (p. 357 and Main Theorem 3.1, p. 360 of {cite}`Megrelishvili2001`). The preprint uses his theorem for the quotient $H_p/N_p$. The proof of {prf:ref}`lem-unitary-representations-increasing-homeomorphisms` was written for this page and uses only the geometry of Hilbert spaces. In a memoir of 2014 Tsankov stated that the homeomorphism group of the pseudo-arc has no nontrivial representation by isometries of a reflexive Banach space (p. 36 of {cite}`Tsankov2014`). The argument given there needs a Roelcke precompact group with a dense image in this group, and by {prf:ref}`prop-pseudo-arc-groups-not-roelcke-precompact` there is none. The preprint points this out, and leaves the question for reflexive Banach spaces open (Section 7 of {cite}`CodenottiLupiniMinimal2026`). Schneider and Solecki proved in 2025 that many groups of measurable functions have no nontrivial unitary representations. They also observed that an invariant measure on a flow of such a group is supported on the set of fixed points (Theorem 5.5 and Remark 5.7, p. 4175 of {cite}`SchneiderSolecki2025`).
