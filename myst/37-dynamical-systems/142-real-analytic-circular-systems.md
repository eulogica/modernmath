(sec-real-analytic-circular-systems)=
# Real-analytic realisation of circular systems

A circular system, which is a shift on sequences that are composed of finite words stage by stage, can often be realised by a diffeomorphism
of the two-dimensional torus that preserves the area and is given near every point by convergent power series. The diffeomorphism is a limit
of conjugates of translations by rational numbers, and the conjugating maps and the translations are changed in turn. If the translation
changes by a sufficiently small amount each time, then the conjugates converge, although the conjugating maps need not converge.

For example, call the lower half of the torus $\mathsf x$ and its upper half $\mathsf y$, let $R$ be the translation of the first coordinate
by $\frac16$, and let $h$ be the map that leaves the left half of the torus fixed and exchanges the two squares in the right half by the
translation of the second coordinate by $\frac12$. The map $hRh^{-1}$ permutes twelve rectangles of width $\frac16$ and height $\frac12$ in
two cycles. One of them stays in the lower half for three steps and then in the upper half for three steps, and the other one does the
opposite. If every third letter of the itinerary $\mathsf{xxxyyy}$, beginning with the first, is replaced by the spacer $\mathsf b$, then
the result is $\mathsf{bxxbyy}$, the circular word that belongs to the word $\mathsf{xy}$. The map $h$ is not continuous, but it adds to the
second coordinate a step function of the first one. Let $p$ be a trigonometric polynomial that is close to this step function outside a
small set. With $p$ in the place of the step function the map $hRh^{-1}$ becomes the real-analytic diffeomorphism $f_1$ of the path

$$
f_t(x_1,x_2)=\Bigl(x_1+\frac t6,\;x_2+p\Bigl(x_1+\frac t6\Bigr)-p(x_1)\Bigr)\qquad(t\in\mathbb{R}),
$$

which starts at the identity and satisfies $f_{t+1}=f_t\circ f_1$. At the next stage the number $\frac16$ is replaced by
$\frac16+\frac1{q_2}$ with a large integer $q_2$, and a second conjugating map appears, which commutes with the translation by $\frac16$.

A path of this kind contains more information than its end. Because of the rule $f_{t+1}=f_t\circ f_1$ the diffeomorphism $f_1$ is the
return map of a flow on the three-dimensional torus that is given by a real-analytic differential equation, and if the path and all its
derivatives depend continuously on a parameter, then so does the equation.

This page contains, as its main results, the theorem that the limit of the conjugated translations in a model that is given by permutations
of rectangles is isomorphic to the circular shift ({prf:ref}`prop-permutation-model-is-isomorphic-to-the-circular-shift`); the approximation
of the permutations of rectangles that commute with a rational translation by real-analytic diffeomorphisms that commute with it, preserve
the area, and have entire lifts ({prf:ref}`prop-analytic-approximation-of-block-permutations`); the theorem that a circular system is
isomorphic to a real-analytic diffeomorphism of the torus that preserves the area, if the number of the words of each stage divides that of
the next stage, if these numbers tend to infinity, and if the numbers of the repetitions grow fast enough
({prf:ref}`thm-real-analytic-realisation-of-circular-systems`); and the theorem that for the circular systems of trees these diffeomorphisms
and paths from the identity to them can be chosen as continuous functions of the tree
({prf:ref}`thm-analytic-interpolation-of-circular-systems`).

It also contains the definition of grids and of the maps that permute their cells ({prf:ref}`def-cell-permutations-of-a-grid`) with their
rules ({prf:ref}`lem-cell-permutations-of-a-grid`); the definition of the permutation model
({prf:ref}`def-permutation-model-of-a-circular-system`), its first step ({prf:ref}`ex-first-step-of-the-permutation-model`), and the
position of its cells ({prf:ref}`lem-cells-of-the-permutation-model`); a set of generators of the alternating group on a rectangular grid
({prf:ref}`lem-corner-cycles-generate-the-alternating-group`); the definition of analytic models of a circular system with their paths
({prf:ref}`def-analytic-model-of-a-circular-system`), an example ({prf:ref}`ex-first-step-of-an-analytic-model`), the rules for the paths
({prf:ref}`lem-paths-of-an-analytic-model`), the choice of the next step ({prf:ref}`lem-next-step-of-an-analytic-model`), and the passage to
the limit ({prf:ref}`prop-limit-of-an-analytic-model`); and the consequence that for the diffeomorphism of a tree the relation to its
inverse decides whether the tree has an infinite branch ({prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches`).

**Conventions.** Here $\mathbb{N}=\{0,1,2,\dots\}$. The torus $\mathbb{T}^2=\mathbb{R}^2/\mathbb{Z}^2$, the projection
$\pi\colon\mathbb{R}^2\to\mathbb{T}^2$, and the Haar measure $\lambda$ with $\lambda(\mathbb{T}^2)=1$ are those of {prf:ref}`def-torus`, and
$\varepsilon_1=(1,0)$ and $\varepsilon_2=(0,1)$. For $v\in\mathbb{R}$ let

$$
R_v\colon\mathbb{T}^2\to\mathbb{T}^2,\qquad R_v(u)=u+\pi(v\varepsilon_1),
$$

be the translation of the first coordinate by $v$. For $z\in\mathbb{C}^2$ let $|z|=\max(|z_1|,|z_2|)$. The group
$\operatorname{Aut}(\mathbb{T}^2,\lambda)$ of the automorphisms of the probability space $(\mathbb{T}^2,\lambda)$ carries the weak topology
({prf:ref}`def-automorphism-group-of-a-probability-space`). A bijective Borel map of $\mathbb{T}^2$ onto itself that preserves $\lambda$ has
a Borel inverse ({prf:ref}`thm-lusin-souslin`), and we use the same letter for the map and for its class in
$\operatorname{Aut}(\mathbb{T}^2,\lambda)$. We fix a complete metric $D$ on $\operatorname{Aut}(\mathbb{T}^2,\lambda)$ that defines the weak
topology ({prf:ref}`thm-automorphism-group-is-polish`(1)). The groups $\operatorname{Diff}^\infty(\mathbb{T}^2)$ of the smooth
diffeomorphisms, with the $C^\infty$ topology, and $\operatorname{Diff}^\omega(\mathbb{T}^2,\lambda)$ of the real-analytic diffeomorphisms
that preserve $\lambda$ are those of [](#sec-groups-of-diffeomorphisms-of-compact-manifolds). Shears of $\mathbb{T}^2$ and entire families
of lifts are those of {prf:ref}`def-shear-of-a-torus` and {prf:ref}`def-entire-family-of-lifts`. An entire family of lifts with one
parameter and the matrix $1$ is written as a pair of maps of $(t,z)\in\mathbb{C}\times\mathbb{C}^2$, and a family without parameters as a
pair of maps of $z\in\mathbb{C}^2$. For $R>0$ let

$$
K_R=\{(t,z)\in\mathbb{C}\times\mathbb{C}^2:|t|\leq R,\ |\operatorname{Im}z_j|\leq R\text{ and }0\leq\operatorname{Re}z_j\leq1\text{ for }j=1,2\}.
$$ (eq-compact-sets-for-entire-lifts)

Uniform construction sequences $(W_n)$, $(k_n)$ and sequences $(\ell_n)$ of repetitions are those of
{prf:ref}`def-uniform-construction-sequence`. The integers $q_n$, $u_n$, and $L_n$, the residues $j_i=j_i^n$, the spacers $\mathsf b$ and
$\mathsf e$, and the circular words $c_n(w)$ are those of {prf:ref}`def-circular-operator`, and the finite sets
$\Lambda_n=W_n\times\{0,1,\dots,q_n-1\}$ of the locations, the coordinates $(i,a,\tau)$ of a number $t<q_{n+1}$, and the maps
$\pi_n\colon\Lambda_{n+1}^*\to\Lambda_n^*$ are those of {prf:ref}`def-locations-in-circular-words`. The maps $\pi_n$ have an index and must
not be confused with the projection $\pi$. We write

$$
s_n=|W_n|,\qquad\alpha_n=\frac{u_n}{q_n},\qquad\alpha_0=0,\qquad\alpha_{n+1}=\alpha_n+\frac1{q_{n+1}}\qquad(n\geq0).
$$ (eq-rotation-numbers-of-a-circular-system)

The last formula holds because $q_{n+1}=q_nL_n$ and $u_{n+1}=u_nL_n+1$. Every element of $W_n$ stands at exactly $k_n/s_n$ places of an
element of $W_{n+1}$, and so $s_n$ divides $k_n$.

(sec-permutation-model)=
## The permutation model

:::{prf:definition} Cell permutations of a grid
:label: def-cell-permutations-of-a-grid

Let $K,S\geq1$ be integers.

1. The *grid* $\mathcal{G}(K,S)$ is the partition of $\mathbb{T}^2$ into the $KS$ *cells*

   $$
     C(c,r)=\pi\Bigl(\Bigl[\frac cK,\frac{c+1}K\Bigr)\times\Bigl[\frac rS,\frac{r+1}S\Bigr)\Bigr)
   $$

   with $0\leq c<K$ and $0\leq r<S$. The cell $C(c,r)$ stands in the *column* $c$ and in the *row* $r$. The same formula defines $C(c,r)$
   for all integers $c$ and $r$, and then $C(c,r)$ depends only on the residue classes of $c$ modulo $K$ and of $r$ modulo $S$.
1. A map $P\colon\mathbb{T}^2\to\mathbb{T}^2$ is a *cell permutation* of $\mathcal{G}(K,S)$ if there is a permutation $\zeta$ of the set of
   the cells with the following property. If $\zeta(C(c,r))=C(c',r')$, then

   $$
     P(u)=u+\pi\Bigl(\frac{c'-c}K,\frac{r'-r}S\Bigr)\qquad\text{for all }u\in C(c,r) .
   $$

   We say that $P$ *translates* the cell $C(c,r)$ onto the cell $C(c',r')$.
1. Let $q,k,S\geq1$ be integers, and let $\beta$ be a permutation of $\{0,1,\dots,k-1\}\times\{0,1,\dots,S-1\}$. The *block permutation*
   $P_{q,\beta}$ is the cell permutation of $\mathcal{G}(qk,S)$ that translates the cell $C(ck+b,r)$ onto the cell $C(ck+b',r')$ with
   $(b',r')=\beta(b,r)$, for all $0\leq c<q$, $0\leq b<k$, and $0\leq r<S$.
:::

The translation in (2) does not change if $c$, $r$, $c'$, and $r'$ are replaced by other representatives of their residue classes, and it
takes $C(c,r)$ onto $C(c',r')$. So every permutation $\zeta$ of the cells belongs to exactly one cell permutation, and $\zeta$ is determined
by it. For $K=1$ and $S\geq2$ the cells are annuli, and the formula says that a cell permutation does not turn them.

:::{prf:lemma} Rules for cell permutations
:label: lem-cell-permutations-of-a-grid

Let $K,S\geq1$ be integers.

1. The cell permutations of $\mathcal{G}(K,S)$ are bijective Borel maps that preserve $\lambda$. They form a group with the composition of
   maps, and this group is isomorphic to the group of the permutations of the set of the cells. The translation $R_{j/K}$ belongs to it for
   every integer $j$.
1. Let $K'$ be a multiple of $K$, and let $S'$ be a multiple of $S$. Then every cell of $\mathcal{G}(K',S')$ is contained in a cell of
   $\mathcal{G}(K,S)$, and every cell permutation of $\mathcal{G}(K,S)$ is a cell permutation of $\mathcal{G}(K',S')$.
1. Let $q,k,S\geq1$ be integers. The map $\beta\mapsto P_{q,\beta}$ is an injective homomorphism on the group of the permutations of
   $\{0,1,\dots,k-1\}\times\{0,1,\dots,S-1\}$, and $P_{q,\beta}$ commutes with $R_{1/q}$.
:::

:::{prf:proof}
(1) A cell permutation $P$ with the permutation $\zeta$ is bijective, because the cells form a partition and $\zeta$ is bijective. It agrees
with a translation on each of the finitely many cells, which are Borel sets, and translations are Borel maps and preserve $\lambda$
({prf:ref}`prop-properties-of-the-torus`). So $P$ is a Borel map that preserves $\lambda$, and it has a Borel inverse, the cell permutation
with $\zeta^{-1}$. If $P'$ is the cell permutation with $\zeta'$, then $P\circ P'$ is the cell permutation with $\zeta\circ\zeta'$. This
proves the first two statements. The map $R_{j/K}$ is the cell permutation that translates $C(c,r)$ onto $C(c+j,r)$.

(2) The first statement is clear from the formula for the cells. A cell permutation of $\mathcal{G}(K,S)$ is on every cell of
$\mathcal{G}(K,S)$ a translation by an element $\pi(m/K,m'/S)$ with $m,m'\in\mathbb{Z}$. This translation takes the cell of
$\mathcal{G}(K',S')$ in the column $c$ and the row $r$ onto the cell of this grid in the column $c+mK'/K$ and the row $r+m'S'/S$, and it has
the form that {prf:ref}`def-cell-permutations-of-a-grid`(2) requires for $K'$ and $S'$. Since the map is bijective, different cells have
different images.

(3) The map $\beta\mapsto P_{q,\beta}$ is an injective homomorphism because of (1). The map $R_{1/q}$ translates $C(ck+b,r)$ onto
$C((c+1)k+b,r)$, where the columns are read modulo $qk$, and $\beta$ does not depend on $c$. So the two maps commute.
:::

:::{prf:definition} Permutation model
:label: def-permutation-model-of-a-circular-system

Let $(W_n)$ and $(k_n)$ form a uniform construction sequence such that $s_n=|W_n|$ divides $s_{n+1}$ for every $n\geq0$, and let $(\ell_n)$
be a sequence of repetitions. A *permutation model* of these data is given by the choices in (1) and (3).

1. For every $n\geq0$ let $\varrho_n\colon W_n\to\{0,1,\dots,s_n-1\}$ be a bijection. It assigns a row of the grid $\mathcal{G}(q_n,s_n)$ to
   every element of $W_n$.
1. For $(w,t)\in\Lambda_n$ let $D_n(w,t)$ be the cell of $\mathcal{G}(q_n,s_n)$ in the column $c$ with $c\equiv tu_n\pmod{q_n}$ and in the
   row $\varrho_n(w)$. Since $u_n$ and $q_n$ have no common prime divisor, $(w,t)\mapsto D_n(w,t)$ is a bijection from $\Lambda_n$ onto the
   set of the cells.
1. For every $n\geq0$ let $\beta_{n+1}$ be a permutation of $\{0,1,\dots,k_n-1\}\times\{0,1,\dots,s_{n+1}-1\}$ with the following property.
   Let $w=w_1\cdots w_{k_n}\in W_{n+1}$ and $0\leq b<k_n$. Then $\beta_{n+1}(b,\varrho_{n+1}(w))=(b',r')$ with

   $$
     \varrho_n(w_{b+1})\,\frac{s_{n+1}}{s_n}\leq r'<\bigl(\varrho_n(w_{b+1})+1\bigr)\,\frac{s_{n+1}}{s_n} .
   $$ (eq-arrangement-of-the-rows)

   Such permutations exist. For $v\in W_n$ there are $s_{n+1}k_n/s_n$ pairs $(b,w)$ with $w_{b+1}=v$, because $v$ stands at $k_n/s_n$ places
   of each of the $s_{n+1}$ words $w$, and there are $k_ns_{n+1}/s_n$ pairs $(b',r')$ for which {eq}`eq-arrangement-of-the-rows` holds with
   $\varrho_n(v)$ in the place of $\varrho_n(w_{b+1})$. So one can match the pairs for each $v$.
1. Let $h^0_{n+1}=P_{q_n,\beta_{n+1}}$, a cell permutation of $\mathcal{G}(q_nk_n,s_{n+1})$. Let $\mathcal{H}^0_0=\mathrm{id}$, and for
   $n\geq0$ let

   $$
     \mathcal{H}^0_{n+1}=\mathcal{H}^0_n\circ h^0_{n+1},\qquad T^0_n=\mathcal{H}^0_n\circ R_{\alpha_n}\circ(\mathcal{H}^0_n)^{-1}.
   $$
:::

The upper index $0$ distinguishes these piecewise translations from the diffeomorphisms that approximate them later. The condition
{eq}`eq-arrangement-of-the-rows` says that $h^0_{n+1}$ takes the subcolumn $b$ of the row of the word $w$, in each of the $q_n$ columns of
the coarse grid $\mathcal{G}(q_n,s_n)$, to a place in the same coarse column and in the coarse row of the letter $w_{b+1}$. So a point that
moves to the right in the row of $w$ visits, after the map $h^0_{n+1}$, the rows of the letters of $w$ in their order. By definition the
maps $\varrho_i$, $\beta_i$, $h^0_i$, and $\mathcal{H}^0_i$ with $i\leq n+1$ do not involve the number $\ell_n$, because $q_n$ depends only
on $k_0,\dots,k_{n-1}$ and $\ell_0,\dots,\ell_{n-1}$.

:::{prf:example} The first step
:label: ex-first-step-of-the-permutation-model

Let $W_0=\{\mathsf x,\mathsf y\}$, $W_1=\{\mathsf{xy},\mathsf{yx}\}$, $k_0=2$, and $\ell_0=3$. Then $q_0=1$, $u_0=0$, $q_1=6$, $u_1=1$, and
$s_0=s_1=2$. Let $\varrho_0(\mathsf x)=0$, $\varrho_0(\mathsf y)=1$, $\varrho_1(\mathsf{xy})=0$, and $\varrho_1(\mathsf{yx})=1$. By
{eq}`eq-arrangement-of-the-rows` the permutation $\beta_1$ of $\{0,1\}\times\{0,1\}$ takes $(0,0)$ and $(1,1)$ to pairs with the second
entry $0$, and it takes $(1,0)$ and $(0,1)$ to pairs with the second entry $1$. One choice is the permutation that fixes $(0,0)$ and $(0,1)$
and exchanges $(1,0)$ and $(1,1)$. For this choice $h^0_1$ is the identity on the left half of the torus, and on the right half it adds
$\frac12$ to the second coordinate. So it is the step shear $S_{2,g}$, where $g$ is $\frac12$ times the indicator function of
$\pi([\frac12,1)\times[0,1))$.

The cell $D_1(\mathsf{xy},t)$ is $\pi([\frac t6,\frac{t+1}6)\times[0,\frac12))$, and $\mathcal{H}^0_1=h^0_1$ leaves it in the row of
$\mathsf x$ for $t\in\{0,1,2\}$ and moves it to the row of $\mathsf y$ for $t\in\{3,4,5\}$. The map $T^0_1$ takes
$\mathcal{H}^0_1(D_1(\mathsf{xy},t))$ to $\mathcal{H}^0_1(D_1(\mathsf{xy},t+1))$ for $t\leq4$. The rows are $\mathsf{xxxyyy}$, and the
circular word is $c_1(\mathsf{xy})=\mathsf{bxxbyy}$. The two words agree at all places without a spacer.
:::

:::{prf:lemma} Position of the cells
:label: lem-cells-of-the-permutation-model

Let a permutation model be given as in {prf:ref}`def-permutation-model-of-a-circular-system`, and let $n\geq0$.

1. The maps $\mathcal{H}^0_n$ and $T^0_n$ are cell permutations of $\mathcal{G}(q_n,s_n)$. So for every $p\in\mathbb{T}^2$ there is exactly
   one location $z_n(p)=(w,t)\in\Lambda_n$ with $p\in\mathcal{H}^0_n(D_n(w,t))$. If $z_n(p)=(w,t)$, then

   $$
     z_n(T^0_n(p))=(w,t'),\qquad t'\in\{0,1,\dots,q_n-1\},\quad t'\equiv t+1\pmod{q_n} .
   $$
1. Let $p\in\mathbb{T}^2$, let $z_{n+1}(p)=(w,t)$ with $w=w_1\cdots w_{k_n}$, and let $(i,a,\tau)$ be the coordinates of $t$. Then

   $$
     z_n(p)=(w_a,t'),\qquad t'\in\{0,1,\dots,q_n-1\},\quad t'\equiv\tau+j_i\pmod{q_n} .
   $$ (eq-position-of-the-cells)

   So $z_n(p)$ is a function of $z_{n+1}(p)$, and $z_n(p)=\pi_n(z_{n+1}(p))$ if $\pi_n(z_{n+1}(p))\neq*$.
1. We have $\lambda(\{p:z_n(p)=x\})=1/(s_nq_n)$ for every $x\in\Lambda_n$, and $\lambda(\{p:\pi_n(z_{n+1}(p))\neq z_n(p)\})=1/\ell_n$.
:::

:::{prf:proof}
(1) We show by induction that $\mathcal{H}^0_n$ is a cell permutation of $\mathcal{G}(q_n,s_n)$. This holds for $n=0$. The number
$q_{n+1}=k_n\ell_nq_n^2$ is a multiple of $q_nk_n$ and of $q_n$, and $s_{n+1}$ is a multiple of $s_n$. So if $\mathcal{H}^0_n$ is a cell
permutation of $\mathcal{G}(q_n,s_n)$, then it is one of $\mathcal{G}(q_{n+1},s_{n+1})$, and so is the cell permutation $h^0_{n+1}$ of
$\mathcal{G}(q_nk_n,s_{n+1})$ ({prf:ref}`lem-cell-permutations-of-a-grid`(2)). Hence their composition $\mathcal{H}^0_{n+1}$ is one, by
{prf:ref}`lem-cell-permutations-of-a-grid`(1). The same lemma shows that $T^0_n$ is a cell permutation, because $\alpha_n=u_n/q_n$. The map
$R_{\alpha_n}$ adds $u_n$ to the number of the column, and so it takes $D_n(w,t)$ onto $D_n(w,t')$. Hence $T^0_n$ takes
$\mathcal{H}^0_n(D_n(w,t))$ onto $\mathcal{H}^0_n(D_n(w,t'))$.

(2) By {eq}`eq-rotation-numbers-of-a-circular-system` the left end of the column of $D_{n+1}(w,t)$ is, modulo $1$, the number

$$
t\alpha_{n+1}=\frac{tu_n}{q_n}+\frac t{q_{n+1}}=\frac{tu_n+i}{q_n}+\frac{a-1}{q_nk_n}+\frac\tau{q_{n+1}},
$$

because $t=iL_n+(a-1)\ell_nq_n+\tau$, $q_{n+1}=q_nL_n$, and $L_n=k_n\ell_nq_n$. Moreover $0\leq\tau<\ell_nq_n$ and
$\ell_nq_n/q_{n+1}=1/(q_nk_n)$. So the column of $D_{n+1}(w,t)$, which has the width $1/q_{n+1}$, is contained in the column $ck_n+(a-1)$ of
$\mathcal{G}(q_nk_n,s_{n+1})$, where $0\leq c<q_n$ and $c\equiv tu_n+i\pmod{q_n}$. The row of $D_{n+1}(w,t)$ is $\varrho_{n+1}(w)$. So
$D_{n+1}(w,t)$ is contained in the cell $C$ of $\mathcal{G}(q_nk_n,s_{n+1})$ in the column $ck_n+(a-1)$ and the row $\varrho_{n+1}(w)$. By
{prf:ref}`def-permutation-model-of-a-circular-system`(3) with $b=a-1$ the map $h^0_{n+1}$ takes $C$ onto the cell of the same grid in a
column $ck_n+b'$ with $0\leq b'<k_n$ and in a row $r'$ with {eq}`eq-arrangement-of-the-rows` for $w_{b+1}=w_a$. The latter cell is contained
in the cell of $\mathcal{G}(q_n,s_n)$ in the column $c$ and the row $\varrho_n(w_a)$.

Since $q_n$ divides $L_n$ and $\ell_nq_n$, we have $t\equiv\tau\pmod{q_n}$. By {eq}`eq-circular-residues` we have $u_nj_i\equiv
i\pmod{q_n}$. So

$$
c\equiv tu_n+i\equiv u_n(\tau+j_i)\equiv u_nt'\pmod{q_n}
$$

with the number $t'$ in {eq}`eq-position-of-the-cells`. Hence $h^0_{n+1}(D_{n+1}(w,t))\subseteq D_n(w_a,t')$. We apply $\mathcal{H}^0_n$ and
get $\mathcal{H}^0_{n+1}(D_{n+1}(w,t))\subseteq\mathcal{H}^0_n(D_n(w_a,t'))$, which is {eq}`eq-position-of-the-cells`. The last statement
follows from {eq}`eq-location-of-the-lower-stage`.

(3) The set $\{p:z_n(p)=x\}$ is a cell of $\mathcal{G}(q_n,s_n)$, and so its measure is $1/(q_ns_n)$. By (2) and
{prf:ref}`def-locations-in-circular-words`(3) we have $\pi_n(z_{n+1}(p))\neq z_n(p)$ if and only if the coordinates of $z_{n+1}(p)$ do not
satisfy $q_n-j_i\leq\tau<\ell_nq_n-j_i$. For fixed $w$, $i$, and $a$ this holds for exactly $q_n$ of the $\ell_nq_n$ values of $\tau$. So it
holds for the fraction $1/\ell_n$ of the elements of $\Lambda_{n+1}$.
:::

The formula {eq}`eq-position-of-the-cells` differs from the circular operator in one point only. In the first $q_n-j_i$ and the last $j_i$
places of a packet the point $p$ still has a location of stage $n$ in the model, while the circular word has a spacer there.

:::{prf:proposition} The permutation model and the circular shift
:label: prop-permutation-model-is-isomorphic-to-the-circular-shift

Let $(W_n)$ and $(k_n)$ form a uniform construction sequence such that $s_n=|W_n|$ divides $s_{n+1}$ for every $n\geq0$ and $s_n\to\infty$,
and let $(\ell_n)$ be a sequence of repetitions. For every permutation model of these data the maps $T^0_n$ converge in
$\operatorname{Aut}(\mathbb{T}^2,\lambda)$ to an automorphism $T^0$. Every Borel map that represents $T^0$ is isomorphic modulo null sets,
for the measure $\lambda$, to the circular shift of the construction sequence with the repetitions $(\ell_n)$ and its measure $\nu$.
:::

:::{prf:proof}
Let $z_n\colon\mathbb{T}^2\to\Lambda_n$ be the maps of {prf:ref}`lem-cells-of-the-permutation-model`, and for $m\geq0$ and $x\in\Lambda_m$
let $A_m(x)=\{p:z_m(p)=x\}$. For fixed $m$ the sets $A_m(x)$ are the cells of $\mathcal{G}(q_m,s_m)$. Since $q_{m+1}\geq2q_m$
({prf:ref}`prop-spacers-of-circular-words`(1)) and $s_m\to\infty$, the widths $1/q_m$ and the heights $1/s_m$ of the cells tend to $0$. So
every open subset of $\mathbb{T}^2$ is the union of the cells that it contains, and the countable family $\mathcal{A}$ of all sets $A_m(x)$
generates the $\sigma$-algebra of the Borel sets.

*Comparison of successive maps.* Let $n\geq0$. We claim that

$$
\begin{aligned}
\lambda\bigl(\{p:z_n(T^0_{n+1}(p))\neq z_n(T^0_n(p))\}\bigr)&\leq\frac1{\ell_nq_n},\\
\lambda\bigl(\{p:z_n((T^0_{n+1})^{-1}(p))\neq z_n((T^0_n)^{-1}(p))\}\bigr)&\leq\frac1{\ell_nq_n} .
\end{aligned}
$$ (eq-successive-maps-of-the-permutation-model)

Let $z_{n+1}(p)=(w,t)$, and let $(i,a,\tau)$ be the coordinates of $t$. Suppose that $\tau<\ell_nq_n-1$. Then $t+1$ has the coordinates
$(i,a,\tau+1)$, and $z_{n+1}(T^0_{n+1}(p))=(w,t+1)$ by {prf:ref}`lem-cells-of-the-permutation-model`(1). By
{prf:ref}`lem-cells-of-the-permutation-model`(2) we have $z_n(p)=(w_a,t')$ and $z_n(T^0_{n+1}(p))=(w_a,t'')$ with $t'\equiv\tau+j_i$ and
$t''\equiv\tau+1+j_i\equiv t'+1$ modulo $q_n$. So $z_n(T^0_{n+1}(p))=z_n(T^0_n(p))$ by {prf:ref}`lem-cells-of-the-permutation-model`(1) for
$n$. The condition $\tau=\ell_nq_n-1$ holds for the fraction $1/(\ell_nq_n)$ of the elements of $\Lambda_{n+1}$, and so the first inequality
follows from {prf:ref}`lem-cells-of-the-permutation-model`(3). In the same way $\tau>0$ implies that
$z_n((T^0_{n+1})^{-1}(p))=z_n((T^0_n)^{-1}(p))$, which gives the second inequality.

*Convergence.* Let $m\leq n$ and $x\in\Lambda_m$. By {prf:ref}`lem-cells-of-the-permutation-model`(2) the location $z_m(p)$ is a function of
$z_n(p)$. So by {eq}`eq-successive-maps-of-the-permutation-model`

$$
\begin{aligned}
\lambda\bigl((T^0_{n+1})^{-1}(A_m(x))\mathbin{\triangle}(T^0_n)^{-1}(A_m(x))\bigr)&\leq\frac1{\ell_nq_n},\\
\lambda\bigl(T^0_{n+1}(A_m(x))\mathbin{\triangle}T^0_n(A_m(x))\bigr)&\leq\frac1{\ell_nq_n},
\end{aligned}
$$

where the second inequality holds because $p\in T^0_n(A_m(x))$ if and only if $z_m((T^0_n)^{-1}(p))=x$. Since
$\sum_n1/(\ell_nq_n)\leq\sum_n1/\ell_n<\infty$, the images and the preimages of the sets of $\mathcal{A}$ under the maps $T^0_n$ form Cauchy
sequences in the measure algebra. By {prf:ref}`prop-cauchy-criterion-for-automorphisms` the maps $T^0_n$ converge to an automorphism $T^0$.
We fix a Borel map $T^0\colon\mathbb{T}^2\to\mathbb{T}^2$ that represents it. It preserves $\lambda$.

*The location of the image.* Let $e_m=\sum_{n\geq m}1/(\ell_nq_n)$. Then $e_m\to0$. For $n\geq m$ the estimate
{eq}`eq-successive-maps-of-the-permutation-model` for the numbers $m,m+1,\dots,n-1$ gives $\lambda(\{p:z_m(T^0_n(p))\neq
z_m(T^0_m(p))\})\leq e_m$. The sets $(T^0_n)^{-1}(A_m(x))$ converge to $(T^0)^{-1}(A_m(x))$ for $n\to\infty$ and each of the finitely many
$x\in\Lambda_m$ ({prf:ref}`prop-convergence-of-automorphisms`(c)), and so $\lambda(\{p:z_m(T^0_n(p))\neq z_m(T^0(p))\})\to0$ for
$n\to\infty$. Hence

$$
\lambda\bigl(\{p:z_m(T^0(p))\neq z_m(T^0_m(p))\}\bigr)\leq e_m\qquad(m\geq0).
$$

Let $B_m$ be the set of the $p$ such that $z_m(T^0(p))\neq z_m(T^0_m(p))$ or $z_m(p)=(w,q_m-1)$ for some $w\in W_m$. Then $\lambda(B_m)\leq
e_m+1/q_m\to0$, and so the set $\bigcup_M\bigcap_{m\geq M}B_m$ is a null set. If $p$ is not in this set, then there are infinitely many $m$
with $p\notin B_m$. For these $m$ we have $z_m(p)=(w,t)$ with $t<q_m-1$ and $z_m(T^0(p))=z_m(T^0_m(p))=(w,t+1)$.

*The isomorphism.* We apply {prf:ref}`prop-maps-into-a-circular-system` to the standard Borel space $\mathbb{T}^2$ with the measure
$\lambda$, to the numbers $N_i=i$, and to the maps $z_i$, which do not take the value $*$. The condition (a) holds by
{prf:ref}`lem-cells-of-the-permutation-model`(3), and the condition (b) holds since the sum in it is $\sum_i1/\ell_i$. The condition of item
(2) of the proposition with $\varepsilon=1$ and $R=T^0$ was proved in the previous paragraph. Let $p$ and $p'$ be different points. If
$z_i(p)=z_i(p')$, then $p$ and $p'$ belong to the same cell of $\mathcal{G}(q_i,s_i)$. This is impossible for all large $i$, because the
diameters of the cells tend to $0$. So item (3) of the proposition applies with $Z_0=\mathbb{T}^2$, and it says that $T^0$ is isomorphic
modulo null sets to the circular shift. Any other Borel map that represents the automorphism $T^0$ can take the place of the one that we
fixed.
:::

(sec-block-permutations)=
## Block permutations and real-analytic diffeomorphisms

The next lemma is about the cells of a rectangular grid, which are represented by the pairs of their columns and rows.

:::{prf:lemma} Corner cycles
:label: lem-corner-cycles-generate-the-alternating-group

Let $K,S\geq2$ be integers, and let $X=\{0,1,\dots,K-1\}\times\{0,1,\dots,S-1\}$. A *corner* of $X$ consists of three elements $p=(b,r)$,
$p'=(b',r)$, and $p''=(b,r')$ of $X$ with $|b-b'|=1$ and $|r-r'|=1$. The cycle of length $3$ that takes $p$ to $p'$, $p'$ to $p''$, and
$p''$ to $p$ and fixes all other elements of $X$ is the *corner cycle* $(p\,p'\,p'')$. The corner cycles generate the alternating group
$\operatorname{Alt}(X)$.
:::

:::{prf:proof}
Let $\Gamma$ be the group that the corner cycles generate. It is contained in $\operatorname{Alt}(X)$
({prf:ref}`prop-alternating-generators`(1)). A *square* is a set $\{b,b+1\}\times\{r,r+1\}\subseteq X$. If one element of a square is left
out, then the other three form a corner, where $p$ is the element opposite to the omitted one. So for any three different elements $x$, $y$,
and $c$ of a square one of the cycles $(x\,y\,c)$ and $(y\,x\,c)$ is a corner cycle, and the other one is its inverse. Hence both belong to
$\Gamma$. By {prf:ref}`prop-alternating-generators`(1) we have $\operatorname{Alt}(Q)\subseteq\Gamma$ for every square $Q$, where a
permutation of a subset is extended by the identity to $X$.

Fix a square, and let $Y\subseteq X$ be a set with the largest possible number of elements among the sets that contain this square and
satisfy $\operatorname{Alt}(Y)\subseteq\Gamma$. Suppose that $Y\neq X$. Two squares that arise from each other by a step of length $1$ in
one of the two directions have two elements in common, any two squares are connected by a chain of such steps, and the squares cover $X$. If
every square that meets $Y$ in at least two elements were contained in $Y$, then along such chains all squares would be contained in $Y$,
and $Y=X$. So there are a square $Q$ and different elements $x$, $y$, and $c$ of $Q$ with $x,y\in Y$ and $c\notin Y$, and
$(x\,y\,c)\in\Gamma$.

Let $x'$ and $y'$ be different elements of $Y$. Since $|Y|\geq4$, the action of $\operatorname{Alt}(Y)$ on $Y$ is $2$-transitive
({prf:ref}`prop-alternating-generators`(2)). So there is $g\in\operatorname{Alt}(Y)$ with $g(x)=x'$ and $g(y)=y'$. It fixes $c$, and
$g\,(x\,y\,c)\,g^{-1}=(x'\,y'\,c)$ belongs to $\Gamma$. So $\Gamma$ contains all cycles of length $3$ on $Y\cup\{c\}$, those that move $c$
and those in $\operatorname{Alt}(Y)$, and hence $\operatorname{Alt}(Y\cup\{c\})\subseteq\Gamma$. This contradicts the choice of $Y$.
Therefore $Y=X$.
:::

For $K=1$ or $S=1$ there are no corners, and the lemma would be false for a row with three elements. This is one reason for the bisection of
the rows in the next proof. The other one is that a block permutation may be odd.

:::{prf:proposition} Approximation of block permutations
:label: prop-analytic-approximation-of-block-permutations

Let $q\geq1$, $k\geq2$, and $S\geq1$ be integers, let $\beta$ be a permutation of $\{0,1,\dots,k-1\}\times\{0,1,\dots,S-1\}$, and let
$P_{q,\beta}$ be its block permutation.

1. The map $P_{q,\beta}$ is a composition of finitely many step shears $S_{j,g}$ of $\mathbb{T}^2$, with $j\in\{1,2\}$, for which the
   function $g$ is invariant under $R_{1/q}$.
1. For every neighbourhood $\mathcal{U}$ of $P_{q,\beta}$ in $\operatorname{Aut}(\mathbb{T}^2,\lambda)$ there is an entire family of lifts
   $(F,G)$ on $\mathbb{T}^2$ without parameters and with the matrix $1$ such that

   $$
     F\Bigl(z+\frac1q\varepsilon_1\Bigr)=F(z)+\frac1q\varepsilon_1\qquad(z\in\mathbb{C}^2),
   $$

   and such that the diffeomorphism $h$ of $\mathbb{T}^2$ with the lift $F$ preserves $\lambda$ and belongs to $\mathcal{U}$.
:::

:::{prf:proof}
(1) *Bisection of the rows.* Let $S'=2S$ and $X=\{0,1,\dots,k-1\}\times\{0,1,\dots,S'-1\}$. Let $\widetilde\beta$ be the permutation of $X$
with $\widetilde\beta(b,2r+e)=(b',2r'+e)$ for $(b',r')=\beta(b,r)$ and $e\in\{0,1\}$. Then $P_{q,\widetilde\beta}=P_{q,\beta}$, because
$(2r'+e)-(2r+e)=2(r'-r)$, so that both maps are the same translation on each half of a cell of $\mathcal{G}(qk,S)$. The set $X$ is the
disjoint union of the two sets with $e=0$ and with $e=1$, and $\widetilde\beta$ acts on each of them as $\beta$. So its sign is
$\operatorname{sgn}(\beta)^2=1$, and $\widetilde\beta\in\operatorname{Alt}(X)$. By
{prf:ref}`lem-corner-cycles-generate-the-alternating-group`, which applies since $k\geq2$ and $S'\geq2$, the permutation $\widetilde\beta$
is a product of corner cycles and of inverses of corner cycles. An inverse of a corner cycle is its square. Since $\zeta\mapsto P_{q,\zeta}$
is a homomorphism ({prf:ref}`lem-cell-permutations-of-a-grid`(3)), it suffices to prove (1) for $P_{q,\zeta}$, where $\zeta=(p\,p'\,p'')$ is
a corner cycle of $X$. Let $p=(b,r)$, $p'=(b+\delta,r)$, and $p''=(b,r+\eta)$ with $\delta,\eta\in\{1,-1\}$.

*Two shears.* Let $V$ be the union of the cells $C(m,r)$ of $\mathcal{G}(qk,S')$ with $0\leq m<qk$, and let $U$ be the union of the cells
$C(ck+b,m)$ with $0\leq c<q$ and $0\leq m<S'$. So $V$ is a row, and $U$ consists of $q$ columns. Let

$$
A=S_{1,g}\quad\text{with }g=\frac\delta{qk}1_V,\qquad B=S_{2,g'}\quad\text{with }g'=\frac\eta{S'}1_U .
$$

These are step shears, the function $g$ does not depend on the first coordinate, and the function $g'$ does not depend on the second
coordinate and is invariant under $R_{1/q}$. The map $A$ is the identity outside $V$, and on $V$ it moves each cell by $\delta$ columns. The
map $B$ is the identity outside $U$, and on $U$ it moves each cell by $\eta$ rows. For $0\leq c<q$ let

$$
Q_c=C(ck+b,r),\qquad Q'_c=C(ck+b+\delta,r),\qquad Q''_c=C(ck+b,r+\eta).
$$

Then $U\cap V=\bigcup_cQ_c$, $A(Q_c)=Q'_c$, and $B(Q_c)=Q''_c$. Since $k\geq2$, the numbers $b+\delta$ and $b-\delta$ are not congruent to
$b$ modulo $k$, and so $A(Q_c)$ and $A^{-1}(Q_c)$ are disjoint from $U$. Since $S'\geq2$, the numbers $r+\eta$ and $r-\eta$ are not
congruent to $r$ modulo $S'$, and so $B(Q_c)$ and $B^{-1}(Q_c)$ are disjoint from $V$.

*The commutator.* We show that $P_{q,\zeta}=A\circ B\circ A^{-1}\circ B^{-1}$. By the choice of $p'$ and $p''$ we have $0\leq b+\delta<k$
and $0\leq r+\eta<S'$, and so $P_{q,\zeta}$ translates $Q_c$ onto $Q'_c$, $Q'_c$ onto $Q''_c$, and $Q''_c$ onto $Q_c$ for every $c$, and it
is the identity on all other cells. Let $u\in\mathbb{T}^2$, and let $v=B^{-1}(u)$.

- Let $u\in Q_c$. Then $v\in B^{-1}(Q_c)$ is not in $V$, and so $A^{-1}(v)=v$ and $B(v)=u$. The result is
  $A(u)=u+\pi(\frac\delta{qk}\varepsilon_1)\in Q'_c$.
- Let $u\in Q'_c$. Then $u\notin U$, and so $v=u$. We have $A^{-1}(u)=u-\pi(\frac\delta{qk}\varepsilon_1)\in Q_c$, and $B$ takes this point
  to $u-\pi(\frac\delta{qk}\varepsilon_1)+\pi(\frac\eta{S'}\varepsilon_2)\in Q''_c$, which is not in $V$ and is fixed by $A$.
- Let $u\in Q''_c$. Then $v=u-\pi(\frac\eta{S'}\varepsilon_2)\in Q_c$, and $A^{-1}(v)\in A^{-1}(Q_c)$ is not in $U$. So $B$ fixes it, and
  $A$ takes it back to $v\in Q_c$.
- Let $u$ belong to none of the sets $Q_c$, $Q'_c$, and $Q''_c$. If $u\in U$, then $u\notin V$, since $U\cap V=\bigcup_cQ_c$. Also $v\in U$
  and $v\notin V$, since otherwise $v\in Q_c$ and $u=B(v)\in Q''_c$ for some $c$. So $A^{-1}(v)=v$, $B(v)=u$, and $A(u)=u$. If $u\notin U$,
  then $v=u$. If moreover $u\notin V$, then all maps fix $u$. If $u\in V\setminus U$, then $A^{-1}(u)\in V$, and $A^{-1}(u)\notin U$, since
  otherwise $A^{-1}(u)\in Q_c$ and $u\in Q'_c$ for some $c$. So $B$ fixes $A^{-1}(u)$, and $A$ takes it back to $u$.

In all cases the image of $u$ is $P_{q,\zeta}(u)$. The inverse of a step shear $S_{j,g}$ is the step shear $S_{j,-g}$
({prf:ref}`prop-approximation-of-step-shears`(1)). So $P_{q,\zeta}$ is a composition of four step shears as in (1). If $\widetilde\beta$ is
the identity, then so is $P_{q,\beta}$, which is the step shear $S_{1,0}$.

(2) Let $P_{q,\beta}=S_{j_1,g_1}\circ\dots\circ S_{j_r,g_r}$ be a composition as in (1). The functions $g_i$ are invariant under the
translation by $\pi(\frac1q\varepsilon_1)$. So {prf:ref}`prop-approximation-of-step-shears`(4) gives holomorphic maps
$F_m,G_m\colon\mathbb{C}\times\mathbb{C}^2\to\mathbb{C}^2$, for $m\geq1$, such that $F_m(1,\cdot)$ and $G_m(1,\cdot)$ are inverse to each
other and commute with the translations by the elements of $\mathbb{Z}^2$ and by $\frac1q\varepsilon_1$, and such that $F_m(1,\cdot)$ is on
$\mathbb{R}^2$ the lift of a real-analytic diffeomorphism $h_m$ that preserves $\lambda$, with $h_m\to P_{q,\beta}$ in the weak topology. In
particular $F_m(1,\cdot)$ maps $\mathbb{R}^2$ onto itself, because it is on $\mathbb{R}^2$ the lift of a homeomorphism, and then
$G_m(1,\cdot)$ maps $\mathbb{R}^2$ onto itself as well. So $(F_m(1,\cdot),G_m(1,\cdot))$ is an entire family of lifts without parameters and
with the matrix $1$. For large $m$ the diffeomorphism $h_m$ belongs to $\mathcal{U}$.
:::

(sec-analytic-models)=
## Analytic models and their paths

In the next definition the maps $h_{n+1}$ take the place of the block permutations $h^0_{n+1}$. The order of the choices is the main point.
First comes the map $h_{n+1}$, then the number $\ell_n$, and with it the translation number $\alpha_{n+1}$.

:::{prf:definition} Analytic model of a circular system
:label: def-analytic-model-of-a-circular-system

Let $(W_n)$ and $(k_n)$ form a uniform construction sequence such that $|W_n|$ divides $|W_{n+1}|$ for every $n\geq0$, let $(\ell_n)$ be a
sequence of repetitions, and let a permutation model of these data be given, with the maps $h^0_n$ and $\mathcal{H}^0_n$ of
{prf:ref}`def-permutation-model-of-a-circular-system`. Let $\alpha_n=u_n/q_n$, and let $N\in\mathbb{N}\cup\{\infty\}$.

1. An *analytic model* of length $N$ consists of entire families of lifts $(F_n,G_n)$ on $\mathbb{T}^2$, for the integers $n$ with $1\leq
   n\leq N$, without parameters and with the matrix $1$, such that the following holds for every integer $n$ with $0\leq n<N$. The
   diffeomorphism $h_{n+1}$ of $\mathbb{T}^2$ with the lift $F_{n+1}$ preserves $\lambda$, and

   $$
     F_{n+1}\Bigl(z+\frac1{q_n}\varepsilon_1\Bigr)=F_{n+1}(z)+\frac1{q_n}\varepsilon_1\qquad(z\in\mathbb{C}^2).
   $$ (eq-symmetry-of-an-analytic-model)
1. Let $H_0=\widetilde H_0=\mathrm{id}$ on $\mathbb{C}^2$ and $\mathcal{H}_0=\mathrm{id}$ on $\mathbb{T}^2$, and for $0\leq n<N$ let

   $$
     H_{n+1}=H_n\circ F_{n+1},\qquad \widetilde H_{n+1}=G_{n+1}\circ \widetilde H_n,\qquad\mathcal{H}_{n+1}=\mathcal{H}_n\circ h_{n+1} .
   $$

   For an integer $n$ with $0\leq n\leq N$ let $T_n=\mathcal{H}_n\circ R_{\alpha_n}\circ\mathcal{H}_n^{-1}$ and

   $$
     E_n(v,z)=H_n\bigl(\widetilde H_n(z)+v\varepsilon_1\bigr)\qquad(v\in\mathbb{C},\ z\in\mathbb{C}^2).
   $$
1. The *paths* of the analytic model are the maps $\Phi_n,\Psi_n\colon\mathbb{C}\times\mathbb{C}^2\to\mathbb{C}^2$ with
   $\Phi_0(t,z)=\Psi_0(t,z)=z$ and

   $$
     \begin{aligned}
     \Phi_{n+1}(t,z)&=\Phi_n\Bigl(t,E_{n+1}\Bigl(\frac t{q_{n+1}},z\Bigr)\Bigr),\\
     \Psi_{n+1}(t,z)&=E_{n+1}\Bigl(-\frac t{q_{n+1}},\Psi_n(t,z)\Bigr)
     \end{aligned}
     \qquad(0\leq n<N).
   $$ (eq-paths-of-an-analytic-model)
1. The analytic model is *convergent* if for every integer $n$ with $0\leq n<N$

   $$
     D\bigl(\mathcal{H}_{n+1}\circ(\mathcal{H}^0_{n+1})^{-1},\ \mathcal{H}_n\circ(\mathcal{H}^0_n)^{-1}\bigr)\leq16^{-n-1}
   $$ (eq-relative-conjugacies)

   and

   $$
     \sup_{K_{n+1}}\bigl(|\Phi_{n+1}-\Phi_n|+|\Psi_{n+1}-\Psi_n|\bigr)\leq16^{-n-1},
   $$ (eq-convergence-of-the-paths)

   where the supremum is over the points $(t,z)$ of the set $K_{n+1}$ of {eq}`eq-compact-sets-for-entire-lifts`, and $D$ is the complete
   metric on $\operatorname{Aut}(\mathbb{T}^2,\lambda)$ that was fixed in the conventions.
:::

The objects $F_n$, $G_n$, $h_n$, $H_n$, $\widetilde H_n$, $\mathcal{H}_n$, $E_n$, $\Phi_n$, and $\Psi_n$ for a given $n$ involve only the
numbers $\ell_i$ with $i<n$. The conditions {eq}`eq-symmetry-of-an-analytic-model` and {eq}`eq-relative-conjugacies` for the index $n$ do
not involve $\ell_n$ either, and in {eq}`eq-convergence-of-the-paths` this number appears only through $q_{n+1}=k_n\ell_nq_n^2$.

:::{prf:example} The first step of an analytic model
:label: ex-first-step-of-an-analytic-model

Let $W_0$, $W_1$, $k_0=2$, $\varrho_0$, $\varrho_1$, and $\beta_1$ be as in {prf:ref}`ex-first-step-of-the-permutation-model`, with an
arbitrary $\ell_0\geq2$. Let $p$ be a trigonometric polynomial of one variable with real values on $\mathbb{R}$, and let

$$
F_1(z)=\bigl(z_1,\,z_2+p(z_1)\bigr),\qquad G_1(z)=\bigl(z_1,\,z_2-p(z_1)\bigr).
$$

This is an analytic model of length $1$, since {eq}`eq-symmetry-of-an-analytic-model` for $n=0$ is a part of the rule for the matrix $1$.
Here $H_1=F_1$, $\widetilde H_1=G_1$, and $q_1=2\ell_0$, and so

$$
E_1(v,z)=\bigl(z_1+v,\,z_2+p(z_1+v)-p(z_1)\bigr),\qquad\Phi_1(t,z)=E_1\Bigl(\frac t{q_1},z\Bigr) .
$$

One sees directly that $\Phi_1(t+1,z)=\Phi_1(t,\Phi_1(1,z))$. If $p$ runs through a sequence that converges in measure to the function with
the values $0$ on $[0,\frac12)$ and $\frac12$ on $[\frac12,1)$, then $h_1$ converges to $h^0_1$ in the weak topology
({prf:ref}`prop-approximation-of-step-shears`(2)), and so {eq}`eq-relative-conjugacies` can be satisfied for $n=0$. Such a polynomial $p$
has large derivatives. But for a fixed $p$ the maps $E_1(t/q_1,z)$ tend to $z$ uniformly on compact sets if $\ell_0\to\infty$. So
{eq}`eq-convergence-of-the-paths` holds for $n=0$ if $\ell_0$ is large enough, and how large it has to be depends on $p$.
:::

:::{prf:lemma} Paths of an analytic model
:label: lem-paths-of-an-analytic-model

Let an analytic model of length $N$ be given as in {prf:ref}`def-analytic-model-of-a-circular-system`, and let $n$ be an integer with $0\leq
n\leq N$.

1. The maps $(v,z)\mapsto E_n(v,z)$ and $(v,z)\mapsto E_n(-v,z)$ form an entire family of lifts with one parameter and the matrix $1$ that
   preserves $\lambda$. We have $E_n(0,z)=z$ and $E_n(v,E_n(v',z))=E_n(v+v',z)$ for $v,v'\in\mathbb{C}$ and $z\in\mathbb{C}^2$. If $n<N$,
   then $E_{n+1}(\alpha_n,z)=E_n(\alpha_n,z)$.
1. The pair $(\Phi_n,\Psi_n)$ is an entire family of lifts with one parameter and the matrix $1$ that preserves $\lambda$. For
   $t\in\mathbb{C}$ and $z\in\mathbb{C}^2$

   $$
     \Phi_n(0,z)=z,\qquad\Phi_n(1,z)=E_n(\alpha_n,z),\qquad\Phi_n(t+1,z)=\Phi_n(t,\Phi_n(1,z)) .
   $$ (eq-return-rule-of-the-paths)

   In particular $\Phi_n(1,\cdot)$ is on $\mathbb{R}^2$ a lift of $T_n$.
:::

:::{prf:proof}
(1) The maps $H_n$ and $\widetilde H_n$ are compositions of holomorphic maps, and so they are holomorphic
({prf:ref}`prop-holomorphic-several-variables-rules`(3)). They are inverse to each other, they commute with the translations by the elements
of $\mathbb{Z}^2$, and they map $\mathbb{R}^2$ into itself. On $\mathbb{R}^2$ the map $H_n$ is a lift of $\mathcal{H}_n=h_1\circ\dots\circ
h_n$, which preserves $\lambda$. So $E_n$ is holomorphic, $E_n(0,z)=H_n(\widetilde H_n(z))=z$, and

$$
\begin{aligned}
E_n(v,E_n(v',z))&=H_n\bigl(\widetilde H_n(H_n(\widetilde H_n(z)+v'\varepsilon_1))+v\varepsilon_1\bigr)\\
&=H_n\bigl(\widetilde H_n(z)+(v+v')\varepsilon_1\bigr)=E_n(v+v',z) .
\end{aligned}
$$

In particular $E_n(v,\cdot)$ and $E_n(-v,\cdot)$ are inverse to each other. Moreover $E_n(v,z+m)=E_n(v,z)+m$ for $m\in\mathbb{Z}^2$, and
$E_n(v,x)\in\mathbb{R}^2$ for $v\in\mathbb{R}$ and $x\in\mathbb{R}^2$. For $v\in\mathbb{R}$ the map $E_n(v,\cdot)$ is a lift of
$\mathcal{H}_n\circ R_v\circ\mathcal{H}_n^{-1}$, which preserves $\lambda$. This proves the first two statements.

Let $n<N$. The number $\alpha_n=u_n/q_n$ is a multiple of $1/q_n$, and $u_n\geq0$. So
$F_{n+1}(z+\alpha_n\varepsilon_1)=F_{n+1}(z)+\alpha_n\varepsilon_1$ by repeated use of {eq}`eq-symmetry-of-an-analytic-model`. Hence

$$
\begin{aligned}
E_{n+1}(\alpha_n,z)&=H_n\bigl(F_{n+1}(G_{n+1}(\widetilde H_n(z))+\alpha_n\varepsilon_1)\bigr)\\
&=H_n\bigl(\widetilde H_n(z)+\alpha_n\varepsilon_1\bigr)=E_n(\alpha_n,z) .
\end{aligned}
$$

(2) We argue by induction on $n$. For $n=0$ all statements hold, because $\alpha_0=0$. Suppose that they hold for some $n<N$. By (1) and
{prf:ref}`cor-small-modifications-of-entire-lifts`, applied to $(\Phi_n,\Psi_n)$, to the family $E_{n+1}(v,z)$ with the inverse
$E_{n+1}(-v,z)$, and to $\delta=1/q_{n+1}$, the pair $(\Phi_{n+1},\Psi_{n+1})$ is an entire family of lifts with the matrix $1$ that
preserves $\lambda$. Clearly $\Phi_{n+1}(0,z)=\Phi_n(0,E_{n+1}(0,z))=z$. Let $\delta=1/q_{n+1}$, so that $\alpha_{n+1}=\alpha_n+\delta$ by
{eq}`eq-rotation-numbers-of-a-circular-system`. Then

$$
\begin{aligned}
\Phi_{n+1}(t+1,z)&=\Phi_n\bigl(t+1,E_{n+1}(\delta t+\delta,z)\bigr)\\
&=\Phi_n\bigl(t,E_n(\alpha_n,E_{n+1}(\delta t+\delta,z))\bigr)\\
&=\Phi_n\bigl(t,E_{n+1}(\alpha_n+\delta t+\delta,z)\bigr)\\
&=\Phi_n\bigl(t,E_{n+1}(\delta t,E_{n+1}(\alpha_{n+1},z))\bigr)\\
&=\Phi_{n+1}\bigl(t,E_{n+1}(\alpha_{n+1},z)\bigr).
\end{aligned}
$$

The first and the last equality are {eq}`eq-paths-of-an-analytic-model`, the second one is {eq}`eq-return-rule-of-the-paths` for $n$, and
the third and the fourth one hold by (1), the third one because $E_n(\alpha_n,\cdot)=E_{n+1}(\alpha_n,\cdot)$. For $t=0$ this gives
$\Phi_{n+1}(1,z)=E_{n+1}(\alpha_{n+1},z)$, and so {eq}`eq-return-rule-of-the-paths` holds for $n+1$. The last statement follows from the
description of $E_n(v,\cdot)$ for real $v$ in the proof of (1).
:::

:::{prf:lemma} The next step
:label: lem-next-step-of-an-analytic-model

Let $n\in\mathbb{N}$, and let an analytic model of length $n$ be given as in {prf:ref}`def-analytic-model-of-a-circular-system`.

1. There is a pair $(F_{n+1},G_{n+1})$ that extends it to an analytic model of length $n+1$ and satisfies {eq}`eq-relative-conjugacies` for
   the index $n$. The conditions on this pair do not involve the numbers $\ell_i$ with $i\geq n$.
1. Let $(F_{n+1},G_{n+1})$ be a pair that extends the analytic model to one of length $n+1$. Then there is a real number $c$ such that
   {eq}`eq-convergence-of-the-paths` holds for the index $n$ whenever $\ell_n\geq c$. The number $c$ depends on the pair and on the given
   analytic model, on $k_n$, $q_n$, and $n$, but not on the numbers $\ell_i$ with $i\geq n$.
:::

:::{prf:proof}
(1) Let first $k_n\geq2$. The map $h\mapsto\mathcal{H}_n\circ h\circ(\mathcal{H}^0_{n+1})^{-1}$ of
$\operatorname{Aut}(\mathbb{T}^2,\lambda)$ into itself is continuous ({prf:ref}`thm-automorphism-group-is-polish`(2)), and it takes
$h^0_{n+1}$ to $\mathcal{H}_n\circ(\mathcal{H}^0_n)^{-1}$, because $\mathcal{H}^0_{n+1}=\mathcal{H}^0_n\circ h^0_{n+1}$. So the
automorphisms $h$ with

$$
D\bigl(\mathcal{H}_n\circ h\circ(\mathcal{H}^0_{n+1})^{-1},\ \mathcal{H}_n\circ(\mathcal{H}^0_n)^{-1}\bigr)<16^{-n-1}
$$

form a neighbourhood of $h^0_{n+1}=P_{q_n,\beta_{n+1}}$. By {prf:ref}`prop-analytic-approximation-of-block-permutations`(2) with $q=q_n$ and
$k=k_n$ it contains the diffeomorphism of an entire family of lifts $(F_{n+1},G_{n+1})$ without parameters that has the matrix $1$,
preserves $\lambda$, and satisfies {eq}`eq-symmetry-of-an-analytic-model`. Let now $k_n=1$. Then $|W_n|$ divides $k_n=1$, and so $W_n$ has
one element, and the elements of $W_{n+1}$ are words of length $1$ over $W_n$. So $W_{n+1}$ has one element as well, $\beta_{n+1}$ is a
permutation of a set with one element, and $h^0_{n+1}=\mathrm{id}$. The pair of $F_{n+1}(z)=G_{n+1}(z)=z$ has the required properties, and
the left-hand side of {eq}`eq-relative-conjugacies` is $0$.

(2) By {prf:ref}`lem-paths-of-an-analytic-model` the maps $\Phi_n$ and $\Psi_n$ and the maps $E_{n+1}(v,z)$ and $E_{n+1}(-v,z)$ form entire
families of lifts with one parameter, and $E_{n+1}(0,z)=z$. These maps do not depend on the numbers $\ell_i$ with $i\geq n$. By
{prf:ref}`cor-small-modifications-of-entire-lifts` there is a number $\delta_*>0$ such that for all $\delta\in(0,\delta_*]$

$$
\begin{aligned}
\sup_{(t,z)\in K_{n+1}}\bigl(&|\Phi_n(t,E_{n+1}(\delta t,z))-\Phi_n(t,z)|\\
&+|E_{n+1}(-\delta t,\Psi_n(t,z))-\Psi_n(t,z)|\bigr)\leq16^{-n-1} .
\end{aligned}
$$

For $\delta=1/q_{n+1}$ this is {eq}`eq-convergence-of-the-paths`. Since $q_{n+1}=k_n\ell_nq_n^2$, we have $1/q_{n+1}\leq\delta_*$ if
$\ell_n\geq c=1/(k_nq_n^2\delta_*)$.
:::

:::{prf:proposition} The limit of an analytic model
:label: prop-limit-of-an-analytic-model

Let $(W_n)$ and $(k_n)$ form a uniform construction sequence such that $|W_n|$ divides $|W_{n+1}|$ for every $n\geq0$ and $|W_n|\to\infty$,
let $(\ell_n)$ be a sequence of repetitions, and let a permutation model of these data and a convergent analytic model of length $\infty$ be
given. Let $\Phi_n$ and $\Psi_n$ be the paths of the analytic model.

1. The maps $\Phi_n$ and $\Psi_n$ converge, uniformly on the sets $\{(t,z):|t|\leq R,\ |\operatorname{Im}z_j|\leq R\text{ for }j=1,2\}$ with
   $R>0$, to maps $\Phi$ and $\Psi$. The pair $(\Phi,\Psi)$ is an entire family of lifts on $\mathbb{T}^2$ with one parameter and the matrix
   $1$ that preserves $\lambda$, and for all $t\in\mathbb{C}$ and $z\in\mathbb{C}^2$

   $$
     \Phi(0,z)=z,\qquad\Phi(t+1,z)=\Phi(t,\Phi(1,z)) .
   $$ (eq-return-rule-of-the-limit)
1. For every integer $M\geq1$

   $$
     \sup_{K_M}\bigl(|\Phi-\Phi_M|+|\Psi-\Psi_M|\bigr)\leq\sum_{n\geq M}16^{-n-1}=\frac{16^{-M}}{15} .
   $$
1. For $r\in\mathbb{R}$ let $f_r$ be the diffeomorphism of $\mathbb{T}^2$ with the lift $\Phi(r,\cdot)$. Then $r\mapsto f_r$ is a
   real-analytic suspension path of $T=f_1$ that preserves $\lambda$, and all $f_r$ belong to
   $\operatorname{Diff}^\omega(\mathbb{T}^2,\lambda)$.
1. The diffeomorphism $T$ is isomorphic modulo null sets, for the measure $\lambda$, to the circular shift of the construction sequence with
   the repetitions $(\ell_n)$ and its measure $\nu$.
:::

:::{prf:proof}
(1) By {prf:ref}`lem-paths-of-an-analytic-model`(2) the pairs $(\Phi_n,\Psi_n)$ are entire families of lifts with the matrix $1$ that
preserve $\lambda$. Since $K_n\subseteq K_{n+1}$, the condition {eq}`eq-convergence-of-the-paths` shows that the sum over $n\geq1$ of the
suprema of $|\Phi_{n+1}-\Phi_n|+|\Psi_{n+1}-\Psi_n|$ on $K_n$ is finite. So {prf:ref}`prop-limits-of-entire-lifts` applies and gives all
statements of (1) except {eq}`eq-return-rule-of-the-limit`. By {eq}`eq-return-rule-of-the-paths` we have $\Phi_n(0,z)=z$ and
$\Phi_n(t+1,z)=\Phi_n(t,\Phi_n(1,z))$. For fixed $t$ and $z$ the points $\Phi_n(1,z)$ converge to $\Phi(1,z)$, the maps $\Phi_n(t,\cdot)$
converge to $\Phi(t,\cdot)$ uniformly on bounded sets, and $\Phi(t,\cdot)$ is continuous. So $\Phi_n(t,\Phi_n(1,z))\to\Phi(t,\Phi(1,z))$,
and {eq}`eq-return-rule-of-the-limit` follows.

(2) For $n\geq M$ we have $K_M\subseteq K_{n+1}$. So the claim follows from {eq}`eq-convergence-of-the-paths` by summation over $n\geq M$.

(3) By (1) we have $f_{r+1}=f_r\circ f_1$ for $r\in\mathbb{R}$. So {prf:ref}`prop-entire-suspension-paths`(1) says that $r\mapsto f_r$ is a
real-analytic suspension path of $f_1$, and by {prf:ref}`lem-lift-of-a-suspension-path`(3) all $f_r$ are real-analytic diffeomorphisms. They
preserve $\lambda$ by (1).

(4) Let $\Theta_n=\mathcal{H}_n\circ(\mathcal{H}^0_n)^{-1}\in\operatorname{Aut}(\mathbb{T}^2,\lambda)$. By {eq}`eq-relative-conjugacies` we
have $D(\Theta_{n+1},\Theta_n)\leq16^{-n-1}$. So $(\Theta_n)$ is a Cauchy sequence for the complete metric $D$, and it converges to an
automorphism $\Theta$. Let $T^0_n=\mathcal{H}^0_n\circ R_{\alpha_n}\circ(\mathcal{H}^0_n)^{-1}$, and let $T^0$ be the limit of these maps
({prf:ref}`prop-permutation-model-is-isomorphic-to-the-circular-shift`). Then

$$
T_n=\mathcal{H}_n\circ R_{\alpha_n}\circ\mathcal{H}_n^{-1}=\Theta_n\circ T^0_n\circ\Theta_n^{-1}\longrightarrow\Theta\circ T^0\circ\Theta^{-1}
$$

in $\operatorname{Aut}(\mathbb{T}^2,\lambda)$, because the operations of this group are continuous
({prf:ref}`thm-automorphism-group-is-polish`(2)). On the other hand $\Phi_n(1,\cdot)$ is a lift of $T_n$ and $\Phi(1,\cdot)$ is a lift of
$T$, and by (1) the maps $\Phi_n(1,\cdot)$ converge to $\Phi(1,\cdot)$ uniformly on $\mathbb{R}^2$. So the homeomorphisms $T_n$ converge
uniformly to $T$, and hence $T_n\to T$ in $\operatorname{Aut}(\mathbb{T}^2,\lambda)$ ({prf:ref}`prop-homeomorphisms-as-automorphisms`(2)). A
limit in this metrizable space is unique, and so $T=\Theta\circ T^0\circ\Theta^{-1}$ in $\operatorname{Aut}(\mathbb{T}^2,\lambda)$. By
{prf:ref}`prop-conjugation-of-automorphisms`(2) the map $T$ is isomorphic modulo null sets to every Borel map that represents $T^0$, and
this one is isomorphic modulo null sets to the circular shift by {prf:ref}`prop-permutation-model-is-isomorphic-to-the-circular-shift`.
Since isomorphism modulo null sets is transitive ({prf:ref}`prop-isomorphism-modulo-null-sets-is-an-equivalence-relation`), the claim
follows.
:::

(sec-realisation-of-circular-systems)=
## Realisation of circular systems

:::{prf:theorem} Real-analytic realisation of circular systems
:label: thm-real-analytic-realisation-of-circular-systems

Let $(W_n)$ and $(k_n)$ form a uniform construction sequence such that $|W_n|$ divides $|W_{n+1}|$ for every $n\geq0$ and $|W_n|\to\infty$.
Then there are functions $c_n\colon\{2,3,4,\dots\}^n\to\mathbb{R}$ for $n\geq0$, where $c_0$ is a number, with the following property. Let
$(\ell_n)$ be a sequence of repetitions with

$$
\ell_n\geq c_n(\ell_0,\dots,\ell_{n-1})\qquad\text{for all }n\geq0 .
$$ (eq-fast-growth-of-the-repetitions)

Then there is an entire family of lifts $(\Phi,\Psi)$ on $\mathbb{T}^2$ with one parameter and the matrix $1$ that preserves $\lambda$, such
that

$$
\Phi(0,z)=z,\qquad\Phi(t+1,z)=\Phi(t,\Phi(1,z))\qquad(t\in\mathbb{C},\ z\in\mathbb{C}^2),
$$

and such that the diffeomorphism $T\in\operatorname{Diff}^\omega(\mathbb{T}^2,\lambda)$ with the lift $\Phi(1,\cdot)$ is isomorphic modulo
null sets, for the measure $\lambda$, to the circular shift of the construction sequence with the repetitions $(\ell_n)$. So the
diffeomorphisms $f_r$ of $\mathbb{T}^2$ with the lifts $\Phi(r,\cdot)$, for $r\in\mathbb{R}$, form a real-analytic suspension path of $T$
that preserves $\lambda$.
:::

:::{prf:proof}
We fix bijections $\varrho_n$ and permutations $\beta_{n+1}$ as in {prf:ref}`def-permutation-model-of-a-circular-system`(1) and (3). They
depend only on the construction sequence. For integers $\ell_0,\dots,\ell_{n-1}\geq2$ the numbers $q_i$ and $u_i$ and the maps
$\mathcal{H}^0_i$ with $i\leq n$ and the map $\mathcal{H}^0_{n+1}$ are defined, and they do not depend on further numbers $\ell_i$.

An analytic model of length $n$ involves only the numbers $\ell_i$ with $i<n$. So we can speak of it if only these numbers are given, and we
put for example $\ell_i=2^{i+1}$ for $i\geq n$ to obtain a sequence of repetitions. By recursion on $n\geq0$ we choose for all integers
$\ell_0,\dots,\ell_{n-1}\geq2$ a pair $(F_{n+1},G_{n+1})$ and a number $c_n(\ell_0,\dots,\ell_{n-1})$. The pairs $(F_i,G_i)$ with $1\leq
i\leq n$ are those that were chosen for $\ell_0,\dots,\ell_{i-2}$, and they form an analytic model of length $n$.
{prf:ref}`lem-next-step-of-an-analytic-model`(1) gives a pair $(F_{n+1},G_{n+1})$ that extends it to an analytic model of length $n+1$ and
satisfies {eq}`eq-relative-conjugacies` for the index $n$, and {prf:ref}`lem-next-step-of-an-analytic-model`(2) gives a number
$c_n(\ell_0,\dots,\ell_{n-1})$ such that {eq}`eq-convergence-of-the-paths` holds for the index $n$ if $\ell_n\geq
c_n(\ell_0,\dots,\ell_{n-1})$.

Let $(\ell_n)$ be a sequence of repetitions with {eq}`eq-fast-growth-of-the-repetitions`. The pairs that belong to it form a convergent
analytic model of length $\infty$, and so the claim follows from {prf:ref}`prop-limit-of-an-analytic-model`(1), (3), and (4).
:::

A sequence of repetitions with {eq}`eq-fast-growth-of-the-repetitions` is found by choosing the numbers $\ell_0,\ell_1,\dots$ one after the
other, for example with $\ell_n\geq2^{n+1}$ to make the sum of the numbers $1/\ell_n$ finite. Further lower bounds for $\ell_n$ that depend
on the earlier numbers can be added. The next theorem makes these choices for all trees at the same time. The trees
$\mathcal{T}\in\mathrm{Tr}_\infty$ and their nodes $\sigma_i(\mathcal{T})$ are those of {prf:ref}`def-space-of-trees` and
{prf:ref}`def-groups-of-a-finite-tree`, and the field $V$ of a suspension path is that of
{prf:ref}`prop-periodic-field-of-a-path-of-diffeomorphisms`. The letter $V$ also stands for the map of a decoration
({prf:ref}`def-admissible-decoration`), but the field always has the index $\mathcal{T}$.

:::{prf:theorem} Analytic interpolation of circular systems
:label: thm-analytic-interpolation-of-circular-systems

Let $(p_n)$, $(b_n)$, $(R_n)$, and $(e_n)$ be parameters of word systems, let every tree $\mathcal{T}\in\mathrm{Tr}_\infty$ have the word
system that is assigned to it in {prf:ref}`thm-word-systems-of-trees-exist`, and let two spacers be fixed. For every $n\geq0$ let $M_n$ be a
function that assigns a real number $M_n(\mathcal{T};\ell_0,\dots,\ell_{n-1})$ to every $\mathcal{T}\in\mathrm{Tr}_\infty$ and all integers
$\ell_0,\dots,\ell_{n-1}\geq2$, and suppose that $M_n(\mathcal{T};\ell_0,\dots,\ell_{n-1})=M_n(\mathcal{T}';\ell_0,\dots,\ell_{n-1})$
whenever $\sigma_i(\mathcal{T})=\sigma_i(\mathcal{T}')$ for all $i\leq n+1$. Let finitely many decorations $(Z,\zeta)$, $V$, $\beta$ be
given, possibly none, such that $V^q$ is ergodic for $\zeta$ for every $q\geq1$. Then one can assign to every
$\mathcal{T}\in\mathrm{Tr}_\infty$ a sequence $(\ell_n(\mathcal{T}))_{n\geq0}$ of integers and an entire family of lifts
$(\Phi^{\mathcal{T}},\Psi^{\mathcal{T}})$ on $\mathbb{T}^2$ with one parameter and the matrix $1$ such that the following holds. Let
$f^{\mathcal{T}}_r$, for $r\in\mathbb{R}$, be the diffeomorphism of $\mathbb{T}^2$ with the lift $\Phi^{\mathcal{T}}(r,\cdot)$, and let
$T_{\mathcal{T}}=f^{\mathcal{T}}_1$.

1. The sequence $(\ell_n(\mathcal{T}))$ is rapid for the parameters and adapted to each of the decorations, and $\ell_n(\mathcal{T})\geq
   M_n(\mathcal{T};\ell_0(\mathcal{T}),\dots,\ell_{n-1}(\mathcal{T}))$ for all $n\geq0$. The number $\ell_n(\mathcal{T})$ depends only on
   the nodes $\sigma_i(\mathcal{T})$ with $i\leq n+1$.
1. For $t\in\mathbb{C}$ and $z\in\mathbb{C}^2$ we have $\Phi^{\mathcal{T}}(0,z)=z$ and
   $\Phi^{\mathcal{T}}(t+1,z)=\Phi^{\mathcal{T}}(t,\Phi^{\mathcal{T}}(1,z))$, and the family preserves $\lambda$. So $r\mapsto
   f^{\mathcal{T}}_r$ is a real-analytic suspension path of $T_{\mathcal{T}}\in\operatorname{Diff}^\omega(\mathbb{T}^2,\lambda)$ that
   preserves $\lambda$. In other words, $f^{\mathcal{T}}_0=\mathrm{id}$ and $f^{\mathcal{T}}_{r+1}=f^{\mathcal{T}}_r\circ T_{\mathcal{T}}$
   for $r\in\mathbb{R}$.
1. The diffeomorphism $T_{\mathcal{T}}$ is isomorphic modulo null sets, for the measure $\lambda$, to the circular shift of the word system
   of $\mathcal{T}$ with the repetitions $(\ell_n(\mathcal{T}))$ and its measure $\nu$.
1. Let $M\geq1$, and let $\mathcal{T},\mathcal{T}'\in\mathrm{Tr}_\infty$ with $\sigma_i(\mathcal{T})=\sigma_i(\mathcal{T}')$ for all $i\leq
   M$. Then, with the set $K_M$ of {eq}`eq-compact-sets-for-entire-lifts`,

   $$
     \sup_{K_M}\bigl(|\Phi^{\mathcal{T}}-\Phi^{\mathcal{T}'}|+|\Psi^{\mathcal{T}}-\Psi^{\mathcal{T}'}|\bigr)\leq\frac{2\cdot16^{-M}}{15} .
   $$
1. If $\mathcal{T}_j\to\mathcal{T}$ in $\mathrm{Tr}_\infty$, then every partial derivative of $\Phi^{\mathcal{T}_j}$ and of
   $\Psi^{\mathcal{T}_j}$ of any order converges to that of $\Phi^{\mathcal{T}}$ and of $\Psi^{\mathcal{T}}$, uniformly on $\{(t,z):|t|\leq
   R,\ |\operatorname{Im}z_1|\leq R,\ |\operatorname{Im}z_2|\leq R\}$ for every $R>0$. The map $\mathcal{T}\mapsto T_{\mathcal{T}}$ is
   continuous as a map into $\operatorname{Diff}^\infty(\mathbb{T}^2)$ and as a map into $\operatorname{Aut}(\mathbb{T}^2,\lambda)$. If
   $V_{\mathcal{T}}$ is the field of the suspension path $r\mapsto f^{\mathcal{T}}_r$, then $\mathcal{T}\mapsto V_{\mathcal{T}}$ is a
   continuous map into $C^\infty(\mathbb{T}^3;\mathbb{R}^2)$.
:::

:::{prf:proof}
For $\mathcal{T}\in\mathrm{Tr}_\infty$ and $n\geq0$ let $\sigma_{\leq n}(\mathcal{T})=(\sigma_0(\mathcal{T}),\dots,\sigma_n(\mathcal{T}))$.

*The choices.* By {prf:ref}`thm-word-systems-of-trees-exist`(2) the sets $W_i$ with $i\leq n$ and the numbers $k_i$ with $i<n$ of the word
system of $\mathcal{T}$ are functions of $\sigma_{\leq n}(\mathcal{T})$. By {prf:ref}`def-word-system-of-a-tree`(3) and (5) they form a
uniform construction sequence, and by {prf:ref}`prop-uniform-distribution-of-old-words`(1) the number $|W_n|$ divides $|W_{n+1}|$ and tends
to $\infty$. For every $n\geq0$ and every value of $\sigma_{\leq n}$ we choose a bijection $\varrho_n$ as in
{prf:ref}`def-permutation-model-of-a-circular-system`(1), and for every $n\geq0$ and every value of $\sigma_{\leq n+1}$ a permutation
$\beta_{n+1}$ as in {prf:ref}`def-permutation-model-of-a-circular-system`(3).

The conditions on an analytic model of length $n+1$ and the condition {eq}`eq-relative-conjugacies` for the index $n$ involve only the sets
$W_i$ and the maps $\varrho_i$ and $\beta_i$ with $i\leq n+1$, the numbers $k_i$ with $i\leq n$, and the numbers $\ell_i$ with $i<n$. All of
these except the $\ell_i$ are functions of $\sigma_{\leq n+1}$. So we can speak of such a model if only a value of $\sigma_{\leq n+1}$ and
the numbers $\ell_0,\dots,\ell_{n-1}$ are given.

By recursion on $n\geq0$ we choose for every value of $\sigma_{\leq n+1}$ and all integers $\ell_0,\dots,\ell_{n-1}\geq2$ a pair
$(F_{n+1},G_{n+1})$ and a real number $c_n$, as in the proof of {prf:ref}`thm-real-analytic-realisation-of-circular-systems`. The pairs
$(F_i,G_i)$ with $1\leq i\leq n$ that were chosen for the values of $\sigma_{\leq i}$ and for $\ell_0,\dots,\ell_{i-2}$ form an analytic
model of length $n$. The pair $(F_{n+1},G_{n+1})$ is one of those that {prf:ref}`lem-next-step-of-an-analytic-model`(1) provides, and $c_n$
is a number as in {prf:ref}`lem-next-step-of-an-analytic-model`(2). So we may write $c_n=c_n(\mathcal{T};\ell_0,\dots,\ell_{n-1})$, and this
number is the same for two trees that have the same nodes $\sigma_i$ for $i\leq n+1$.

*Items (1), (2), and (3).* The functions $\max(M_n,c_n)$ satisfy the condition that {prf:ref}`prop-choice-of-repetitions` imposes on the
functions $\Phi_n$ there. By {prf:ref}`lem-repetitions-adapted-to-a-decoration`(3), or by {prf:ref}`prop-choice-of-repetitions` if no
decoration is given, one can assign to every $\mathcal{T}\in\mathrm{Tr}_\infty$ a sequence $(\ell_n(\mathcal{T}))$ that is rapid and adapted
to each of the decorations, that satisfies

$$
\ell_n(\mathcal{T})\geq\max(M_n,c_n)\bigl(\mathcal{T};\ell_0(\mathcal{T}),\dots,\ell_{n-1}(\mathcal{T})\bigr)\qquad(n\geq0),
$$

and for which $\ell_n(\mathcal{T})$ depends only on $\sigma_{\leq n+1}(\mathcal{T})$. This proves (1). A rapid sequence is a sequence of
repetitions. The pairs $(F_n,G_n)$ that belong to $\mathcal{T}$ and to the numbers $\ell_i(\mathcal{T})$ form a convergent analytic model of
length $\infty$, because $\ell_n(\mathcal{T})\geq c_n$ for every $n$. Let $\Phi^{\mathcal{T}}_n$ and $\Psi^{\mathcal{T}}_n$ be its paths,
and let $\Phi^{\mathcal{T}}$ and $\Psi^{\mathcal{T}}$ be their limits. Then (2) and (3) follow from
{prf:ref}`prop-limit-of-an-analytic-model`(1), (3), and (4).

*Item (4).* Let $\sigma_{\leq M}(\mathcal{T})=\sigma_{\leq M}(\mathcal{T}')$ with $M\geq1$. By (1) the numbers $\ell_i$ with $i\leq M-1$ are
the same for the two trees, and so are the sets $W_i$ with $i\leq M$ and the numbers $k_i$ with $i\leq M-1$. Hence the numbers $q_i$ and
$u_i$ and the pairs $(F_i,G_i)$ with $1\leq i\leq M$ are the same, since the pair with the index $i$ was chosen for the value of
$\sigma_{\leq i}$ and for the numbers $\ell_0,\dots,\ell_{i-2}$. So $\Phi^{\mathcal{T}}_M=\Phi^{\mathcal{T}'}_M$ and
$\Psi^{\mathcal{T}}_M=\Psi^{\mathcal{T}'}_M$. The claim follows from {prf:ref}`prop-limit-of-an-analytic-model`(2) for the two trees and the
triangle inequality.

*Item (5).* Let $\mathcal{T}_j\to\mathcal{T}$, let $R>0$, and let $M\geq R+1$ be an integer. By {prf:ref}`prop-stages-of-a-tree`(4) we have
$\sigma_{\leq M}(\mathcal{T}_j)=\sigma_{\leq M}(\mathcal{T})$ for all large $j$. The differences
$\Phi^{\mathcal{T}_j}(t,z)-\Phi^{\mathcal{T}}(t,z)$ and $\Psi^{\mathcal{T}_j}(t,z)-\Psi^{\mathcal{T}}(t,z)$ are $\mathbb{Z}^2$-periodic in
$z$, because all these families have the matrix $1$. So by (4) they are at most $16^{-M}$ in absolute value at all points with $|t|\leq M$
and $|\operatorname{Im}z_1|,|\operatorname{Im}z_2|\leq M$. If $|t|\leq R$ and $|\operatorname{Im}z_1|,|\operatorname{Im}z_2|\leq R$, then
the polydisc of radius $1$ around $(t,z)$ in $\mathbb{C}^3$ is contained in the set of these points. By Cauchy's inequalities
({prf:ref}`thm-cauchy-inequalities-polydisc`(3)) the partial derivatives of the components of the two differences with the multi-index
$\gamma\in\mathbb{N}^3$ are at most $\gamma!\,16^{-M}$ at $(t,z)$. As $M$ can be chosen arbitrarily large, the first statement follows.

The space $\mathrm{Tr}_\infty$ is metrizable, as a subspace of a countable product of discrete spaces with two points. So it is enough to
consider convergent sequences for the other statements. The maps $\Phi^{\mathcal{T}_j}(1,\cdot)$ and $\Phi^{\mathcal{T}}(1,\cdot)$ are on
$\mathbb{R}^2$ lifts of $T_{\mathcal{T}_j}$ and $T_{\mathcal{T}}$ with the same matrix, and their differences converge to $0$ with all
derivatives, uniformly on $\mathbb{R}^2$. So $T_{\mathcal{T}_j}\to T_{\mathcal{T}}$ in $\operatorname{Diff}^\infty(\mathbb{T}^2)$
({prf:ref}`prop-smooth-topology-on-maps-of-tori`(2)), and then also in $\operatorname{Aut}(\mathbb{T}^2,\lambda)$
({prf:ref}`prop-volume-preserving-diffeomorphisms-form-a-closed-subgroup`(2)). By {prf:ref}`prop-entire-suspension-paths`(1) the lifts of
the suspension paths are the restrictions of $\Phi^{\mathcal{T}_j}$ and $\Phi^{\mathcal{T}}$ to $\mathbb{R}\times\mathbb{R}^2$. They
converge with all derivatives, uniformly on $[-R,R]\times\mathbb{R}^2$ for every $R>0$. So $V_{\mathcal{T}_j}\to V_{\mathcal{T}}$ in
$C^\infty(\mathbb{T}^3;\mathbb{R}^2)$ by {prf:ref}`prop-convergence-of-suspension-paths`.
:::

In item (2) the rule for $t+1$ holds for the lifts, and not only for the maps of the torus. In item (5) no estimate of the derivatives of
the conjugating maps $H_n$ is needed, because every derivative of an entire function is controlled by the function on a larger set.

:::{prf:corollary} Infinite branches and the inverse diffeomorphism
:label: cor-analytic-diffeomorphisms-and-infinite-branches

In the situation of {prf:ref}`thm-analytic-interpolation-of-circular-systems` let $\mathcal{T}\in\mathrm{Tr}_\infty$ and
$T=T_{\mathcal{T}}$.

1. The diffeomorphisms $T$ and $T^{-1}$ are ergodic for $\lambda$, and $h_\lambda(T)=0$.
1. The following are equivalent: (a) the tree $\mathcal{T}$ has an infinite branch; (b) $T$ and $T^{-1}$ are isomorphic modulo null sets for
   $\lambda$; (c) $T$ and $T^{-1}$ are Kakutani equivalent.
1. Let $(Z,\zeta)$, $V$, and $\beta$ form one of the given decorations, and suppose that it is admissible. Let $V'$ be a bijective map of a
   probability space $(Z',\zeta')$ onto itself such that $V'$ and $V'^{-1}$ are measurable and preserve $\zeta'$, and suppose that $V'$ is
   isomorphic modulo null sets to $V$. Then $T\times V'$ and $T^{-1}\times V'$ are ergodic for $\lambda\otimes\zeta'$, and the conditions in
   (2) are equivalent to each of the following: (d) $T\times V'$ and $T^{-1}\times V'$ are isomorphic modulo null sets; (e) $T\times V'$ and
   $T^{-1}\times V'$ are Kakutani equivalent.
:::

:::{prf:proof}
The map $T$ is a homeomorphism that preserves $\lambda$, and by {prf:ref}`thm-analytic-interpolation-of-circular-systems`(1) and (3) it is
isomorphic modulo null sets to the circular shift $\sigma$ of the word system of $\mathcal{T}$ with a rapid sequence of repetitions, which
is adapted to all given decorations.

(1) The shift $\sigma$ is ergodic ({prf:ref}`thm-circular-shift-is-ergodic`) and has the entropy $0$
({prf:ref}`prop-circular-shift-has-entropy-zero`). So $T$ is ergodic by {prf:ref}`prop-ergodicity-under-isomorphism`, and $h_\lambda(T)=0$
by {prf:ref}`cor-measure-entropy-is-an-isomorphism-invariant`. A measurable set is almost invariant under $T^{-1}$ if and only if it is
almost invariant under $T$, because $T$ preserves $\lambda$. So $T^{-1}$ is ergodic as well.

(2) and (3) These are the statements of {prf:ref}`cor-branches-and-products-with-decorations` for $R=T$. Its equivalence of (a), (b), and
(c) holds for all rapid sequences.
:::

% history

Diffeomorphisms of the form $T_n=\mathcal{H}_n\circ R_{\alpha_n}\circ\mathcal{H}_n^{-1}$, in which the conjugating maps and the numbers
$\alpha_n$ are changed in turn, belong to the method of approximation by conjugation. Foreman and Weiss (Section 6, pp. 25–26 of the arXiv
version of {cite}`ForemanWeiss2019AnosovKatok`) ascribe it to Anosov and Katok. They say that Anosov and Katok obtained diffeomorphisms of
the disc, the annulus, and the torus that preserve the area and are weakly mixing, and that the presentation in their own paper is a
variation of known results.

In the same paper Foreman and Weiss proved that the diffeomorphisms that are built by the untwisted form of this method, with some
requirements, are isomorphic to strongly uniform circular systems (Theorem 58, p. 63, and Corollary 59, p. 64 of the arXiv version of
{cite}`ForemanWeiss2019AnosovKatok`). Conversely, a strongly uniform circular system is isomorphic to a smooth diffeomorphism of the torus,
the disc, or the annulus that preserves the area, if $k_n$, $\ell_n$, and $s_n$ tend to infinity, $s_n$ divides $k_n$ and $s_{n+1}$, and the
numbers $\ell_n$ grow sufficiently fast (Theorem 60, pp. 64–65 of the arXiv version of {cite}`ForemanWeiss2019AnosovKatok`). The passage
from the words to a permutation of rectangles in {prf:ref}`def-permutation-model-of-a-circular-system` is from there (Lemma 34, p. 31 of the
arXiv version of {cite}`ForemanWeiss2019AnosovKatok`), and so are the inductive choice of the bounds for $\ell_n$ after the choice of the
conjugating map, and the remark that the first sets of words determine the diffeomorphism up to a small error (Section 6.3, p. 39, and
Proposition 61, p. 65 of the arXiv version of {cite}`ForemanWeiss2019AnosovKatok`). The locators for this paper refer to version 2 of
arXiv:1508.00627. The authors used the realisation in their proof that the isomorphism relation between ergodic diffeomorphisms of the torus
is not a Borel set (Corollary 4, p. 5 of version 2 of arXiv:1705.04414 of {cite}`ForemanWeiss2022`).

A smooth diffeomorphism that permutes rectangles approximately can be the identity near the boundary of the array of the rectangles (Theorem
35, p. 32 of the arXiv version of {cite}`ForemanWeiss2019AnosovKatok`). This is impossible for real-analytic diffeomorphisms other than the
identity. Banerjee (Section 4 of the arXiv version of {cite}`Banerjee2017`) used compositions of shears of the torus by step functions,
which are approximated by real-analytic diffeomorphisms, and attributed the idea to an article of Katok of 1973. Banerjee and Kunde
{cite:p}`BanerjeeKunde2019` developed the method of approximation by conjugation for such compositions. They proved that every permutation
of the cells of a grid that commutes with the translation by $1/q$ is such a composition, and that it is approximated by real-analytic
diffeomorphisms with the same symmetry (Propositions 4.14 and 4.15 and Theorem 4.16 of {cite}`BanerjeeKunde2022`). With this they showed
that the circular systems of Foreman and Weiss are isomorphic to real-analytic diffeomorphisms of the torus that preserve the area, under
the same conditions on $k_n$, $\ell_n$, and $s_n$ (Theorem G of {cite}`BanerjeeKunde2022`). Two such diffeomorphisms are close to each other
if the words of the first stages are the same (Proposition 5.8 of {cite}`BanerjeeKunde2022`). The numbers of the statements are those of the
version in the journal.

The paths of {prf:ref}`def-analytic-model-of-a-circular-system` are from a preprint of Lupini of December 2026, which has not been refereed.
There the theorem on the continuous choice for trees is a step in the construction of real-analytic diffeomorphisms and flows on tori of
higher dimension (Theorem 5.1, p. 20 of {cite}`LupiniFiveTorus2026`). The path makes it possible to write the suspensions of the
diffeomorphism and of its inverse as real-analytic flows on the three-dimensional torus (Section 5.4, p. 23 of {cite}`LupiniFiveTorus2026`).
The proof on this page follows the preprint in the permutation model, the commutator of two shears, the corner cycles, the comparison of the
conjugating maps, and the return rule of the paths (Sections 5.1–5.3, pp. 21–23 of {cite}`LupiniFiveTorus2026`). It differs in some places.
The isomorphism with the circular shift is obtained from the locations of a point, and not from the windows of its name. The alternating
group on the grid is generated by means of a largest set of cells, while the preprint adds the cells row by row. The theorem for a single
construction sequence with a path is not stated in the preprint, which treats the words of trees, but its proof is the same. For
{prf:ref}`cor-analytic-diffeomorphisms-and-infinite-branches` the preprint proves the equivalences for the circular shifts (Section 3.2, pp.
12–13, and Theorem 4.1, p. 13 of {cite}`LupiniFiveTorus2026`).
