(sec-infinite-loop-spaces)=
# Infinite loop spaces and maps to finite complexes

An infinite loop space is a space that is the space of loops of a second space, which is the space of loops of a third space, and so on. For example,
the union $SU(\infty)$ of the special unitary groups $SU(n)$ is an infinite loop space up to weak homotopy equivalence, by a periodicity theorem, which says that $U(\infty)$ is weakly equivalent to its double loop space. If a path-connected CW complex
is an infinite loop space and its fundamental group is a torsion group, all its maps to the profinite completion of a finite nilpotent CW complex are null-homotopic. This gives a theorem of Borsuk–Ulam type for them, in which no homotopy group of the space
has to vanish.

This page contains the following statements.

- {prf:ref}`def-pointed-mapping-space`: spaces of pointed maps and loop spaces.
- {prf:ref}`lem-cw-mapping-space`: continuous families of maps on a CW complex.
- {prf:ref}`def-infinite-loop-space`: infinite loop spaces.
- {prf:ref}`thm-classical-groups-infinite-loop`: the infinite classical groups are infinite loop spaces.
- {prf:ref}`thm-abelian-groups-infinite-loop`: path-connected abelian topological groups are infinite loop spaces.
- {prf:ref}`def-nilpotent-space`: nilpotent spaces.
- {prf:ref}`prop-nilpotent-orbit-spaces`: orbit spaces of free actions on simply connected spaces.
- {prf:ref}`ex-nilpotent-spheres`: rotations of spheres of odd dimension.
- {prf:ref}`thm-null-mapping-spaces`: spaces of maps into profinite completions.
- {prf:ref}`lem-zabrodsky`: invariant maps on a product with a free complex.
- {prf:ref}`thm-no-map-infinite-loop`: there is no equivariant map from an infinite loop space to a finite free nilpotent complex.
- {prf:ref}`thm-coincidence-infinite-loop`: maps from an infinite loop space to a Euclidean space have coincidences along orbits.

The last theorem is used in [](#sec-torsion-fixed-points) to find fixed points in compact spaces on which a topological group acts. Homotopy groups and CW complexes are treated in
[](#sec-homotopy-groups), and $G$-CW complexes in [](#sec-equivariant-cw-complexes).

## Mapping spaces and infinite loop spaces

:::{prf:definition} Pointed mapping space
:label: def-pointed-mapping-space

A *pointed space* is a topological space with a chosen point, its *base point*. For pointed spaces $(X,x_0)$ and $(Y,y_0)$ let $\operatorname{Map}_*(X,Y)$ be the set of the continuous maps $f\colon X\to Y$ with
$f(x_0)=y_0$, with the topology induced by the compact-open topology. Its base point is the constant map. The *loop space* $\Omega Y$ of a pointed space $Y$ is the space $\operatorname{Map}_*(S^1,Y)$.
:::

:::{prf:lemma} Families of maps on CW complexes
:label: lem-cw-mapping-space

Let $X$ be a CW complex, $Q$ a finite CW complex, and $Z$ a topological space. A map $g\colon Q\to C_c(X,Z)$ is continuous if and only if the map $X\times Q\to Z$, $(x,q)\mapsto g(q)(x)$, is continuous.
:::

:::{prf:proof}
If the map on $X\times Q$ is continuous, so is $g$, by {prf:ref}`thm-compact-open-curry`(i). Let $g$ be continuous. For a finite subcomplex $C$ of $X$ the restriction of maps $C_c(X,Z)\to C_c(C,Z)$ is continuous. Since $C$ is a compact Hausdorff space, the map
$C\times Q\to Z$ is continuous by {prf:ref}`thm-compact-open-curry`(ii). So the inverse image in $X\times Q$ of a closed set of $Z$ has a closed intersection with every set $C\times Q$, and it is closed by {prf:ref}`prop-cw-basic`(iv).
:::

:::{prf:definition} Infinite loop space
:label: def-infinite-loop-space

Two topological spaces $X$ and $X'$ are *weakly equivalent* if there are spaces $X=W_0,W_1,\dots,W_r=X'$ and, for every $i$ with $1\leq i\leq r$, a weak homotopy equivalence $W_{i-1}\to W_i$ or $W_i\to W_{i-1}$. An *infinite loop space* is a
pointed space $X_0$ for which there are pointed spaces $X_1,X_2,\dots$ and weak homotopy equivalences $X_i\to\Omega X_{i+1}$ for all $i\geq0$ that preserve base points.
:::

Weakly equivalent spaces have isomorphic homotopy groups. The results below are on spaces that are weakly equivalent to an infinite loop space, so it does not matter that the maps $X_i\to\Omega X_{i+1}$ are only weak homotopy equivalences.

:::{prf:theorem} Classical groups
:label: thm-classical-groups-infinite-loop

Let $G$ be one of the groups $SU(\infty)=\bigcup_nSU(n)$, $SO(\infty)=\bigcup_nSO(n)$, and $Sp(\infty)=\bigcup_nSp(n)$ with the final topology. Then $G$ is path-connected and weakly equivalent to an infinite loop space. The groups $SU(\infty)$ and $Sp(\infty)$ are simply connected,
and the fundamental group of $SO(\infty)$ has two elements. The theorem is given here without proof.
:::

:::{prf:theorem} Abelian topological groups
:label: thm-abelian-groups-infinite-loop

Every path-connected abelian topological group is weakly equivalent to an infinite loop space. The theorem is given here without proof.
:::

## Nilpotent spaces and free actions

Let $Y$ be a topological space, $\gamma$ a path in $Y$ from $y$ to $y'$, and $n\geq1$. Let $\alpha\colon[0,1]^n\to Y$ be continuous with $\alpha=y'$ on $\partial[0,1]^n$. There is a homotopy $(\alpha_t)$ with $\alpha_0=\alpha$ and $\alpha_t(s)=\gamma(1-t)$ for $s\in\partial[0,1]^n$
({prf:ref}`thm-cw-homotopy-extension`), and the class $\gamma\cdot[\alpha]\in\pi_n(Y,y)$ of $\alpha_1$ depends only on the class of $\alpha$ in $\pi_n(Y,y')$ and on the homotopy class of $\gamma$ relative to $\{0,1\}$. The map
$[\alpha]\mapsto\gamma\cdot[\alpha]$ is an isomorphism $\pi_n(Y,y')\to\pi_n(Y,y)$. For loops $\gamma$ at $y$ this defines an action of $\pi_1(Y,y)$ on $\pi_n(Y,y)$ by automorphisms.

:::{prf:definition} Nilpotent space
:label: def-nilpotent-space

An action of a group $G$ by automorphisms on an abelian group $A$ is *nilpotent* if there are $G$-invariant subgroups $A=A_0\supseteq A_1\supseteq\dots\supseteq A_r=\{0\}$ such that $G$ acts trivially on every quotient $A_{i-1}/A_i$. A path-connected CW complex $Y$ is
*nilpotent* if $\pi_1(Y,y)$ is a nilpotent group that acts nilpotently on $\pi_n(Y,y)$ for every $n\geq2$ and one, hence every, $y\in Y$.
:::

Let $Y$ be a simply connected space with an action of a group $G$ by homeomorphisms, let $y\in Y$, and let $n\geq2$. For $g\in G$ there is a path $\gamma_g$ from $y$ to $gy$, and all such paths are homotopic relative to $\{0,1\}$. So

$$
g\cdot[\alpha]=\gamma_g\cdot[g\circ\alpha]
$$

is a well-defined element of $\pi_n(Y,y)$ for $[\alpha]\in\pi_n(Y,y)$, and this defines an action of $G$ on $\pi_n(Y,y)$ by automorphisms.

:::{prf:proposition} Orbit spaces of free actions
:label: prop-nilpotent-orbit-spaces

Let $G$ be a finite group and $Y$ a finite free $G$-CW complex that is simply connected as a space. Then $Y/G$ is a finite path-connected CW complex whose fundamental group is isomorphic to $G$. It is nilpotent if and only if the group $G$ is nilpotent and acts nilpotently on $\pi_n(Y,y)$ for every
$n\geq2$.
:::

:::{prf:proof}
The projection $p\colon Y\to Y/G$ is a covering map, and the first assertion holds, by {prf:ref}`prop-g-cw-discrete` and {prf:ref}`thm-covering-homotopy`. Let $b=p(y)$. For $g\in G$ the loop $p\circ\gamma_g$ at $b$ is the image of a path in $Y$ that starts at $y$ and
ends at $gy$. By {prf:ref}`thm-covering-homotopy`(i) every loop at $b$ is homotopic relative to $\{0,1\}$ to exactly one of the loops $p\circ\gamma_g$, since its lift that starts at $y$ ends at a point $gy$ and is homotopic to $\gamma_g$. For $n\geq2$ the map $p_*\colon\pi_n(Y,y)\to\pi_n(Y/G,b)$ is an
isomorphism, and

$$
p_*(g\cdot[\alpha])=[p\circ\gamma_g]\cdot[p\circ g\circ\alpha]=[p\circ\gamma_g]\cdot p_*[\alpha] .
$$

So a subgroup of $\pi_n(Y,y)$ is $G$-invariant if and only if its image is $\pi_1(Y/G,b)$-invariant, and $G$ acts trivially on a quotient of two such subgroups if and only if $\pi_1(Y/G,b)$ acts trivially on the quotient of the images.
:::

:::{prf:example} Rotations of spheres of odd dimension
:label: ex-nilpotent-spheres

Let $n\geq2$, and let the cyclic group $C_m$ act on $S^{2n-1}$ by $a(z_1,\dots,z_n)=(\zeta^{q_1}z_1,\dots,\zeta^{q_n}z_n)$ as in {prf:ref}`ex-free-cyclic-spheres`(ii). The sphere is simply connected by {prf:ref}`thm-spheres-connected`. The maps

$$
h_t(z_1,\dots,z_n)=(e^{2\pi itq_1/m}z_1,\dots,e^{2\pi itq_n/m}z_n),\qquad 0\leq t\leq1,
$$

form a homotopy from the identity to $a$. With $\gamma_a(t)=h_t(y)$ the maps $h_{1-t}\circ\alpha$ show that $\gamma_a\cdot[a\circ\alpha]=[\alpha]$ for every $[\alpha]\in\pi_k(S^{2n-1},y)$. So $C_m$, which is abelian, acts trivially on the homotopy groups. By {prf:ref}`prop-nilpotent-orbit-spaces` the orbit space $S^{2n-1}/C_m$ is a nilpotent finite CW complex. For $m=2$ this is the
real projective space of dimension $2n-1$.
:::

## Maps from infinite loop spaces

:::{prf:theorem} Maps into profinite completions
:label: thm-null-mapping-spaces

Let $B$ be a finite nilpotent CW complex. There are a path-connected CW complex $\widehat B$, the *profinite completion* of $B$, and a continuous map $c\colon B\to\widehat B$ with the following properties. The theorem is given here without proof.

1. If $\pi_1(B,b)$ is finite, then $c_*\colon\pi_1(B,b)\to\pi_1(\widehat B,c(b))$ is an isomorphism.
2. Let $X$ be a path-connected CW complex. Suppose that $\pi_1(X)$ is finite and $\pi_n(X)$ is trivial for all but finitely many $n$, or that $X$ is weakly equivalent to an infinite loop space and $\pi_1(X)$ is a torsion group. Then the space $\operatorname{Map}_*(X,\widehat B)$ is weakly
   contractible, for every base point of $X$ in a cell of dimension $0$ and every base point of $\widehat B$.
:::

In the following lemma $X\times K$ need not be a CW complex for the product topology. This is the reason for the condition on finite subcomplexes.

:::{prf:lemma} Invariant maps on products
:label: lem-zabrodsky

Let $G$ be a discrete group, $K$ a free $G$-CW complex, $X$ a path-connected CW complex with an action of $G$ by homeomorphisms, and $Z$ a topological space. Let $x_0$ be a cell of $X$ of dimension $0$, and suppose that $\operatorname{Map}_*((X,x_0),(Z,z))$ is weakly contractible for every
$z\in Z$. Let $\varphi\colon X\times K\to Z$ be a map with $\varphi(gx,gy)=\varphi(x,y)$ for all $g\in G$, $x\in X$, and $y\in K$, whose restriction to $X\times C$ is continuous for every finite subcomplex $C$ of the CW complex $K$. Then there are a continuous map $\psi\colon K\to Z$ with $\psi(gy)=\psi(y)$ for all $g\in G$ and
$y\in K$, and a map $N\colon X\times K\times[0,1]\to Z$ with

$$
N(x,y,0)=\varphi(x,y),\qquad N(x,y,1)=\psi(y),\qquad N(gx,gy,t)=N(x,y,t),
$$

whose restriction to $X\times C\times[0,1]$ is continuous for every finite subcomplex $C$ of $K$.
:::

:::{prf:proof}
*First step.* Let $J$ be the disc $D^n$ with $n\geq0$, let $\partial J=S^{n-1}$, and let $f\colon X\times J\to Z$ be a continuous map such that $f(x,q)$ does not depend on $x$ if $q\in\partial J$. We show that there is a continuous map $H\colon X\times J\times[0,1]\to Z$ with $H(x,q,0)=f(x,q)$, with
$H(x,q,1)=f(x_0,q)$, and with $H(x,q,t)=f(x,q)$ for $q\in\partial J$. Let $W=J\times[0,1]$ and $\partial W=(J\times\{0,1\})\cup(\partial J\times[0,1])$. The pair consisting of $W$ and $\partial W$ is homeomorphic to $D^{n+1}$ and $S^n$, and $W$ is a finite CW complex with $\partial W$ as a subcomplex. So

$$
A=(X\times\partial W)\cup(\{x_0\}\times W)
$$

is a subcomplex of the CW complex $X\times W$. The conditions on $H$, together with $H(x_0,q,t)=f(x_0,q)$, define a continuous map $H_A\colon A\to Z$, and we have to extend it to $X\times W$. Let $(r_s)_{0\leq s\leq1}$ be a homotopy from the identity of $W$ to a constant map. The homotopy $(x_0,w)\mapsto H_A(x_0,r_s(w))$ on the
subcomplex $\{x_0\}\times W$ extends to a homotopy on $A$ from $H_A$ to a map $H_A'$, which is constant on $\{x_0\}\times W$ with a value $z$. By {prf:ref}`thm-cw-homotopy-extension` it suffices to extend $H_A'$ to $X\times W$. For $w\in\partial W$ the map $x\mapsto H_A'(x,w)$ is an element of $\operatorname{Map}_*((X,x_0),(Z,z))$. By
{prf:ref}`lem-cw-mapping-space` this defines a continuous map from $\partial W$ to this space. It has a continuous extension to $W$, by {prf:ref}`prop-extension-over-discs`. By {prf:ref}`lem-cw-mapping-space` again the extension gives a continuous map $X\times W\to Z$, and it has the value $z$ on $\{x_0\}\times W$. So it extends
$H_A'$.

*Second step.* We define $N$ and $\psi$ on $X\times K_n\times[0,1]$ and $K_n$ by induction on $n$. Suppose that they are defined for $K_{n-1}$, and let $\Phi\colon G\times D^n\to K$ be the characteristic map of a free cell of dimension $n$. Let $J=(D^n\times\{0\})\cup(S^{n-1}\times[0,1])$. The pair
consisting of $J$ and $\partial J=S^{n-1}\times\{1\}$ is homeomorphic to $D^n$ and $S^{n-1}$. The map $f\colon X\times J\to Z$ with

$$
f(x,s,0)=\varphi(x,\Phi(e,s)),\qquad f(x,s,t)=N(x,\Phi(e,s),t)\quad(s\in S^{n-1})
$$

is continuous, and $f(x,q)$ does not depend on $x$ for $q\in\partial J$. Let $H$ be as in the first step. There is a continuous surjection $\rho\colon J\times[0,1]\to D^n\times[0,1]$ that maps $(q,0)$ to $q$ for $q\in J$, that maps $J\times\{1\}$ onto $D^n\times\{1\}$, and that identifies two points only if they are $(q,t)$ and $(q,t')$ with $q\in\partial J$.
Indeed, there is a homeomorphism of $D^n\times[0,1]$ onto $D^{n+1}$ that maps $J$ and $D^n\times\{1\}$ onto the two closed half-spheres, and one takes the line segments that are orthogonal to the equatorial plane. Let $A\subseteq X\times D^n\times[0,1]$ be a set with a closed inverse image under
$\mathrm{id}_X\times\rho$. For every finite subcomplex $C$ of $X$ the set $A\cap(C\times D^n\times[0,1])$ is the image of a compact set, so it is closed, and $A$ is closed by {prf:ref}`prop-cw-basic`(iv). So $\mathrm{id}_X\times\rho$ is a quotient map, and $H$ defines a continuous map $\overline H\colon X\times D^n\times[0,1]\to Z$ that extends $f$ and for which $\overline H(x,s,1)$ does not depend on $x$. Put

$$
N(gx,\Phi(g,s),t)=\overline H(x,s,t),\qquad\psi(\Phi(g,s))=\overline H(x,s,1).
$$

This is well defined, because the complex is free and $N$ is already invariant on $X\times K_{n-1}\times[0,1]$, and it has the required invariance. For a finite subcomplex $C$ of $K$ the map $N$ is continuous on $X\times C\times[0,1]$, by {prf:ref}`prop-cw-basic`(i) and (iv), since its compositions with the maps
$\Phi_{e'}\times\Phi_{e''}\times\mathrm{id}$ for cells $e'$ of $X$ and $e''$ of $C$ are continuous. So $\psi$ is continuous on every finite subcomplex, and hence on $K$.
:::

:::{prf:theorem} Maps from infinite loop spaces to finite complexes
:label: thm-no-map-infinite-loop

Let $G$ be a finite nilpotent group with more than one element. Let $X$ be a path-connected $G$-space that is weakly equivalent to an infinite loop space and whose fundamental group is a torsion group. Let $Y$ be a finite free $G$-CW complex that is simply connected as a space, such that $G$ acts nilpotently on $\pi_n(Y,y)$ for every
$n\geq2$. Then there is no $G$-map $X\to Y$.
:::

:::{prf:proof}
By {prf:ref}`thm-free-g-approximation` there are a free $G$-CW complex $K$ and a $G$-map $K\to X$ that is a weak homotopy equivalence. Composition with it turns a $G$-map $X\to Y$ into a $G$-map $K\to Y$. So we may replace $X$ by $K$, and assume that $X$ is a free $G$-CW complex. Suppose that $f\colon X\to Y$ is a $G$-map. The
orbit space $B=Y/G$ is a finite nilpotent CW complex with a finite fundamental group, by {prf:ref}`prop-nilpotent-orbit-spaces`. Let $p\colon Y\to B$ be the projection, and let $c\colon B\to\widehat B$ be as in {prf:ref}`thm-null-mapping-spaces`. Let $EG$ and $BG$ be as in {prf:ref}`cor-universal-free-space`, with projection $\pi\colon EG\to BG$.

The map $\varphi\colon X\times EG\to\widehat B$, $\varphi(x,y)=c(p(f(x)))$, is continuous and satisfies $\varphi(gx,gy)=\varphi(x,y)$. By {prf:ref}`thm-null-mapping-spaces`(ii) the hypotheses of {prf:ref}`lem-zabrodsky` hold for $X$, $K=EG$, and $Z=\widehat B$. Let $\psi$ and $N$ be as in the lemma. Since $\psi$ is constant on
the orbits, $\psi=\overline\psi\circ\pi$ with a continuous map $\overline\psi\colon BG\to\widehat B$. The CW complex $BG$ is path-connected with a finite fundamental group and trivial higher homotopy groups. So the space of pointed maps $BG\to\widehat B$ is path-connected, and $\overline\psi$ is null-homotopic, by {prf:ref}`lem-cw-mapping-space`.

Let $g\in G$ with $g\neq e$, let $x\in X$ and $y\in EG$, and let $\omega=(\omega_1,\omega_2)$ be a path in $X\times EG$ from $(x,y)$ to $(gx,gy)$. The maps $\lambda_t\colon[0,1]\to\widehat B$, $\lambda_t(s)=N(\omega_1(s),\omega_2(s),t)$, are closed paths, since $N(gx,gy,t)=N(x,y,t)$. They form a homotopy, since $\omega_2([0,1])$ is contained in a finite
subcomplex. The closed path $\lambda_1=\overline\psi\circ\pi\circ\omega_2$ is homotopic to a constant path through closed paths, since $\overline\psi$ is null-homotopic. So there is a homotopy through closed paths from $\lambda_0=c\circ p\circ f\circ\omega_1$ to a constant path. As in the proof of {prf:ref}`prop-extension-over-discs`, the map $S^1\to\widehat B$ defined by $\lambda_0$ extends to
$D^2$, so the class of $\lambda_0$ in $\pi_1(\widehat B)$ is trivial. By {prf:ref}`thm-null-mapping-spaces`(i) the class of the loop $p\circ f\circ\omega_1$ in $\pi_1(B)$ is trivial. By {prf:ref}`thm-covering-homotopy`(i) the path $f\circ\omega_1$ in $Y$, which is a lift of this loop, has the same end point as the constant path. But it goes from $f(x)$ to
$f(gx)=gf(x)\neq f(x)$. This is a contradiction.
:::

:::{prf:theorem} Coincidences on infinite loop spaces
:label: thm-coincidence-infinite-loop

Let $p$ be a prime number and $C_p$ a cyclic group of order $p$ with generator $a$. Let $X$ be a path-connected $C_p$-space that is weakly equivalent to an infinite loop space and whose fundamental group is a torsion group. For every $m\geq1$ and every continuous map $F\colon X\to\mathbb{R}^m$ there is a point $x\in X$ with
$F(ax)=F(x)$.
:::

:::{prf:proof}
Suppose that $F(ax)\neq F(x)$ for all $x\in X$. This remains true if $\mathbb{R}^m$ is embedded in a larger Euclidean space, so we may assume that $m$ is even and $m\geq4$. By {prf:ref}`lem-cyclic-shift-sphere` there is a $C_p$-map from $X$ to $S(V)$, and $S(V)$ is isomorphic to $S^{2n-1}$ with $n=m(p-1)/2\geq2$ and an action as in
{prf:ref}`ex-free-cyclic-spheres`(ii). For $p=2$ this holds because $x\mapsto-x$ is the multiplication of all coordinates of $\mathbb{C}^{m/2}$ by $e^{2\pi i/2}$. By {prf:ref}`ex-nilpotent-spheres` this sphere is a finite free $C_p$-CW complex as in {prf:ref}`thm-no-map-infinite-loop`, so there is no such map.
:::

For $p=2$ and the sphere $X=S^k$ with $ax=-x$, {prf:ref}`thm-orbit-coincidence` gives the conclusion only for $m\leq k$, and it fails for $m>k$, as the inclusion $S^k\to\mathbb{R}^{k+1}$ shows. The special unitary group $SU(\infty)$ is not weakly contractible, but {prf:ref}`thm-coincidence-infinite-loop` applies to it for all $m$.

% history

Bott proved in 1959 that the homotopy groups of the infinite classical groups are periodic {cite:p}`Bott1959`. The structure of an infinite loop space on these groups is treated in the lecture notes of Boardman and Vogt of 1973, where it comes from the direct sum of matrices (Theorem 6.38 and (6.39), pp. 211–213 of {cite}`BoardmanVogt1973`). They had announced their results in 1968, and they report that several other authors, among them Segal
and Beck, soon found other proofs (pp. V–VI of {cite}`BoardmanVogt1973`). In their definition of an infinite loop space the maps $X_i\to\Omega X_{i+1}$ of {prf:ref}`def-infinite-loop-space` are homotopy equivalences (Definition 1.28, p. 24 of {cite}`BoardmanVogt1973`).

Boardman and Vogt attribute to Milgram, in a paper of 1967, the theorem that a connected abelian monoid has the weak homotopy type of an infinite loop space (p. VII and Proposition 1.29, p. 24 of {cite}`BoardmanVogt1973`); {prf:ref}`thm-abelian-groups-infinite-loop` is its analogue for groups. Milgram states that a connected abelian associative H-space with unit is weakly equivalent to an $n$-th loop space for every $n\geq1$, and obtains it by iterating a construction of
classifying spaces that gives an H-space of the same kind again (Theorems 1.6 and 5.1, pp. 244 and 249 of {cite}`Milgram1967`). Segal studied in 1974 generalisations of the notion of an abelian topological group that lead to infinite loop spaces
{cite:p}`Segal1974`. Nilpotent spaces are the subject of a book of Hilton, Mislin, and Roitberg {cite:p}`HiltonMislinRoitberg1975`; the action of the fundamental group on the homotopy groups is described here as in the book of tom Dieck {cite:p}`tomDieck2008`. Sullivan introduced the profinite completion of a space {cite:p}`Sullivan1974`.

Miller proved in 1984 that the space of pointed maps from the classifying space of a finite group to a finite CW complex is weakly contractible {cite:p}`Miller1984`. Zabrodsky deduced results on maps from spaces with finitely many homotopy groups {cite:p}`Zabrodsky1987`, and McGibbon proved the theorem on maps from infinite loop spaces in 1996 {cite:p}`McGibbon1996`. {prf:ref}`lem-zabrodsky` is a version of a lemma of
Zabrodsky, which is stated by McGibbon for fibre bundles.

Let $a=\operatorname{diag}(-1,-1,1,1,\dots)$. A preprint of Codenotti and Lupini of September 2026, on joint work with Geiß, proves that there is no continuous map $f$ from $SU(\infty)$ to a sphere of finite dimension with $f(ag)=-f(g)$ for all $g$ {cite:p}`LupiniInductive2026`. {prf:ref}`thm-no-map-infinite-loop` and {prf:ref}`thm-coincidence-infinite-loop` are from a manuscript of Codenotti, Geiß, and Lupini of December 2026 {cite:p}`CodenottiGeissLupini2026`, where $X$ is also assumed to be homotopy equivalent to a CW complex. The use of
{prf:ref}`thm-free-g-approximation` makes this assumption unnecessary. The preprint and the manuscript have not been refereed.
