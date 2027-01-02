(sec-convex-bodies)=
# Convex bodies

A convex body is a nonempty compact convex set. Convex bodies can be added and multiplied by real numbers, and the Hausdorff distance makes the set of all convex bodies in a normed space a metric space. For example, the convex bodies in $\mathbb{R}$ are the intervals $[a,b]$ with $a\le b$. The sum of $[a,b]$ and $[c,d]$ is
$[a+c,b+d]$, and their distance is $\max\{|a-c|,|b-d|\}$.

In many respects these sets behave like vectors. A summand that occurs on both sides of an equation can be cancelled, and the metric space of convex bodies is isometric to a convex cone in a Banach space, in such a way that sums of sets correspond to sums of vectors. In a normed space of finite dimension, every sequence of convex bodies in a fixed ball
has a subsequence that converges to a convex body. With this fact one can often show that an extremal problem for convex bodies has a solution.

This page contains the following statements.

* {prf:ref}`def-convex-body` and {prf:ref}`prop-sums-and-multiples-of-convex-bodies`: convex bodies, their sums, and their multiples.
* {prf:ref}`ex-sums-and-multiples-of-sets`: where the rules fail for other sets and for negative numbers.
* {prf:ref}`thm-cancellation-law-for-convex-sets` and {prf:ref}`ex-conditions-in-the-cancellation-law`: the cancellation law and its conditions.
* {prf:ref}`prop-intersection-of-dilations`: a convex body as the intersection of larger multiples.
* {prf:ref}`prop-hausdorff-distance-of-convex-bodies`: the Hausdorff distance of sums and multiples.
* {prf:ref}`prop-hausdorff-distance-of-convex-hulls`: convex hulls, and the approximation by polytopes.
* {prf:ref}`thm-completeness-of-the-space-of-convex-bodies`: completeness of the space of convex bodies.
* {prf:ref}`thm-blaschke-selection-theorem`: Blaschke's selection theorem.
* {prf:ref}`thm-embedding-of-the-space-of-convex-bodies`: the embedding into a Banach space.

Throughout, $X$ is a real Hausdorff topological vector space ({prf:ref}`def-topological-vector-space`). For subsets $A$ and $B$ of $X$ and $c\in\mathbb{R}$ we write $A+B=\{a+b:a\in A,\ b\in B\}$, $cA=\{ca:a\in A\}$, $-A=(-1)A$, and $A-B=A+(-B)$. The convex hull of $A$ is $\operatorname{conv}A$ ({prf:ref}`def-convex-hull`).

(sec-sums-and-multiples-of-convex-bodies)=
## Sums and multiples

:::{prf:definition} Convex bodies
:label: def-convex-body

A *convex body* in $X$ is a nonempty compact convex subset of $X$. The set of all convex bodies in $X$ is denoted by $\mathcal{C}(X)$.
:::

So a set with one point is a convex body, and so is a segment in the plane. The interior of a convex body may be empty.

:::{prf:proposition} Sums and multiples of convex bodies
:label: prop-sums-and-multiples-of-convex-bodies

Let $K,L,M\in\mathcal{C}(X)$ and $a,b\in\mathbb{R}$.

1. The sets $K+L$ and $aK$ are convex bodies.
1. We have $K+L=L+K$, $(K+L)+M=K+(L+M)$, $K+\{0\}=K$, $a(K+L)=aK+aL$, $a(bK)=(ab)K$, $1K=K$, and $0K=\{0\}$.
1. If $a\ge0$ and $b\ge0$, then $(a+b)K=aK+bK$. So $\mathcal{C}(X)$ is a semimodule over the semiring $[0,\infty)$.
1. If $0\in K$ and $0\le a\le b$, then $aK\subseteq bK$.
1. If $-K=K$, then $0\in K$.
:::

:::{prf:proof}
(1) The set $K\times L$ is compact ({prf:ref}`thm-tychonoff`), and $K+L$ is its image under the addition, which is continuous. So $K+L$ is compact ({prf:ref}`prop-compact-sets`(3)), and it is convex by {prf:ref}`prop-sum-convex`. The set $aK$ is the image of $K$ under the continuous linear map $x\mapsto ax$, so
it is compact and convex.

(2) These rules follow from the same rules for vectors.

(3) The set $(a+b)K$ is contained in $aK+bK$, since $(a+b)x=ax+bx$. Conversely, let $x,y\in K$. If $a+b=0$, then $a=b=0$ and $ax+by=0\in(a+b)K$. Otherwise $z=\frac a{a+b}x+\frac b{a+b}y$ belongs to $K$, and $ax+by=(a+b)z$. Together with (2) this gives the rules of a semimodule.

(4) If $b=0$, then $a=0$. Let $b>0$ and $x\in K$. Then $ax=b\bigl(\frac abx+(1-\frac ab)0\bigr)\in bK$.

(5) For $x\in K$ we have $-x\in K$, and so $0=\frac12x+\frac12(-x)\in K$.
:::

:::{prf:example} Sums and multiples of sets
:label: ex-sums-and-multiples-of-sets

1. The set $A=\{0,1\}$ in $\mathbb{R}$ is compact, but not convex. Here $2A=\{0,2\}$ and $A+A=\{0,1,2\}$, so item (3) of {prf:ref}`prop-sums-and-multiples-of-convex-bodies` fails for $A$.
1. Let $K$ be a convex body with more than one point. Then $K-K$ contains $x-y\ne0$ for two different points $x,y\in K$, so $K+(-1)K\ne\{0\}=0K$. Hence item (3) fails for numbers of different signs. The convex body $K-K$ is called the *difference body* of $K$, and it satisfies $-(K-K)=K-K$.
1. If $K$ and $L$ are convex bodies with $K+L=\{0\}$, then both have only one point, since $K+y=\{0\}$ for every $y\in L$. So no convex body with more than one point has an inverse for the addition.
:::

Although there are no inverses, equal summands can be cancelled.

:::{prf:theorem} Cancellation law
:label: thm-cancellation-law-for-convex-sets

Let $A$, $B$, and $C$ be subsets of $X$ with $A+C\subseteq B+C$. If $B$ is closed and convex, and $C$ is bounded and not empty, then $A\subseteq B$. In particular, if $K$, $L$, and $M$ are convex bodies with $K+M=L+M$, then $K=L$.
:::

:::{prf:proof}
Let $a\in A$ and $c_0\in C$. Since $A+C\subseteq B+C$, we find one after the other $b_n\in B$ and $c_n\in C$ for $n\ge1$ with $a+c_{n-1}=b_n+c_n$. The sum of the first $n$ of these equations is $na+c_0=b_1+\dots+b_n+c_n$, and so

$$
a=\frac{b_1+\dots+b_n}n+\frac1n(c_n-c_0).
$$

The first summand belongs to the convex set $B$. The set $C-C$ is bounded ({prf:ref}`prop-tvs-bounded-sets`(2)). So for every neighbourhood $V$ of $0$ we have $\frac1n(c_n-c_0)\in V$ for all large $n$. Hence $a$ belongs to the closure of $B$, which is $B$.

Convex bodies are bounded by {prf:ref}`prop-tvs-bounded-sets`(3). They are closed, because $X$ is a Hausdorff space ({prf:ref}`prop-compact-sets-r1`). So the first assertion gives $K\subseteq L$ and $L\subseteq K$.
:::

:::{prf:example} Conditions in the cancellation law
:label: ex-conditions-in-the-cancellation-law

None of the conditions in {prf:ref}`thm-cancellation-law-for-convex-sets` can be omitted, even in $X=\mathbb{R}$.

1. The set $C$ must not be empty: for $A=\{1\}$, $B=\{0\}$, and $C=\emptyset$ we have $A+C=\emptyset=B+C$.
1. The set $C$ must be bounded: for $A=\{1\}$, $B=\{0\}$, and $C=\mathbb{R}$ we have $A+C=\mathbb{R}=B+C$.
1. The set $B$ must be convex: for $A=[0,1]$, $B=\{0,1\}$, and $C=[0,1]$ we have $A+C=[0,2]=B+C$.
1. The set $B$ must be closed: for $A=[0,1]$ and $B=C=(0,1)$ we have $A+C=(0,2)=B+C$.
:::

:::{prf:proposition} Intersections of dilations
:label: prop-intersection-of-dilations

Let $K$ be a closed convex subset of $X$ with $0\in K$, for example a convex body that contains $0$, and let $(u_n)$ be a sequence of nonnegative real numbers that converges to $0$. Then

$$
\bigcap_n(1+u_n)K=K.
$$
:::

:::{prf:proof}
Let $x\in K$. Then $\frac1{1+u_n}x\in K$, because $K$ is convex and contains $0$, and so $x\in(1+u_n)K$ for all $n$. Conversely, let $x$ belong to the intersection. The points $\frac1{1+u_n}x$ belong to $K$ and converge to $x$, and $K$ is closed. So $x\in K$.
:::

(sec-hausdorff-distance-of-convex-bodies)=
## The Hausdorff distance of convex bodies

In the rest of this page $X$ is a real normed space, and $B_X=\{x\in X:\|x\|\le1\}$. Let $\mathcal{K}(X)$ be the set of nonempty compact subsets of $X$ with the Hausdorff metric $d_H$ ({prf:ref}`def-hausdorff-metric`). Then $\mathcal{C}(X)$ is a subset of $\mathcal{K}(X)$, and it is a metric space with the same metric. For $L\in\mathcal{K}(X)$ and
$r\ge0$ the set $L+rB_X$ consists of the points whose distance from $L$ is at most $r$, because a continuous function on the compact set $L$ has a minimum. So $L+rB_X$ is closed.

:::{prf:proposition} Hausdorff distance of convex bodies
:label: prop-hausdorff-distance-of-convex-bodies

Let $K,L,K',L',M\in\mathcal{C}(X)$ and $a,b\in\mathbb{R}$.

1. The number $d_H(K,L)$ is the least $r\ge0$ with $K\subseteq L+rB_X$ and $L\subseteq K+rB_X$.
1. We have $d_H(K+K',L+L')\le d_H(K,L)+d_H(K',L')$ and $d_H(K+M,L+M)=d_H(K,L)$.
1. We have $d_H(aK,aL)=|a|\,d_H(K,L)$ and $d_H(aK,bK)\le|a-b|\sup_{x\in K}\|x\|$.

So the maps $(K,L)\mapsto K+L$ and $(a,K)\mapsto aK$ are continuous on $\mathcal{C}(X)\times\mathcal{C}(X)$ and on $\mathbb{R}\times\mathcal{C}(X)$.
:::

:::{prf:proof}
(1) This is {prf:ref}`prop-hausdorff-distance`(1), because $L+rB_X$ and $K+rB_X$ are the closed thickenings of $L$ and $K$.

(2) Let $r=d_H(K,L)$ and $r'=d_H(K',L')$. Since $B_X$ is convex, $rB_X+r'B_X=(r+r')B_X$, as in {prf:ref}`prop-sums-and-multiples-of-convex-bodies`(3). So $K+K'\subseteq L+L'+(r+r')B_X$, and the two pairs can be exchanged. This proves the inequality, and for $K'=L'=M$ it gives
$d_H(K+M,L+M)\le d_H(K,L)$. Let $s=d_H(K+M,L+M)$. Then $K+M\subseteq(L+sB_X)+M$. The set $L+sB_X$ is closed, and it is convex by {prf:ref}`prop-sum-convex`. Since $M$ is bounded, $K\subseteq L+sB_X$ by {prf:ref}`thm-cancellation-law-for-convex-sets`. In the same way $L\subseteq K+sB_X$, and so $d_H(K,L)\le s$.

(3) The map $x\mapsto ax$ multiplies all distances by $|a|$. For $x\in K$ the distance of $ax$ and $bx$ is $|a-b|\,\|x\|$.

The addition is continuous by (2). The inequality $d_H(aK,bL)\le d_H(aK,bK)+|b|\,d_H(K,L)$ and (3) show that the multiplication is continuous.
:::

:::{prf:proposition} Convex hulls and approximation by polytopes
:label: prop-hausdorff-distance-of-convex-hulls

1. If $A$ and $C$ are nonempty subsets of $X$, then $d_H(\operatorname{conv}A,\operatorname{conv}C)\le d_H(A,C)$.
1. The convex hull of a nonempty finite subset of $X$ is a convex body.
1. For every $K\in\mathcal{C}(X)$ and every $\varepsilon>0$ there is a nonempty finite set $S\subseteq K$ with $d_H(\operatorname{conv}S,K)\le\varepsilon$.
:::

:::{prf:proof}
(1) Let $r>d_H(A,C)$. By {prf:ref}`prop-hausdorff-distance`(1) we have $A\subseteq C+rB_X\subseteq\operatorname{conv}C+rB_X$. The last set is convex ({prf:ref}`prop-sum-convex`), so it contains $\operatorname{conv}A$. The sets $A$ and $C$ can be exchanged, and hence $d_H(\operatorname{conv}A,\operatorname{conv}C)\le r$.

(2) Let $S=\{s_1,\dots,s_n\}$. The set $\Delta$ of all $w\in[0,1]^n$ with $w_1+\dots+w_n=1$ is compact ({prf:ref}`thm-heine-borel`), and $\operatorname{conv}S$ is the image of $\Delta$ under the continuous map $w\mapsto\sum_iw_is_i$ by {prf:ref}`thm-convex-hull-combinations`. So $\operatorname{conv}S$ is compact
({prf:ref}`prop-compact-sets`(3)).

(3) Since $K$ is compact, there is a finite set $S\subseteq K$ such that every point of $K$ has distance less than $\varepsilon$ from some point of $S$. Then $d_H(S,K)\le\varepsilon$, and the assertion follows from (1), because $\operatorname{conv}K=K$.
:::

:::{prf:theorem} Completeness of the space of convex bodies
:label: thm-completeness-of-the-space-of-convex-bodies

The set $\mathcal{C}(X)$ is closed in $\mathcal{K}(X)$. The metric space $\mathcal{C}(X)$ is complete if and only if $X$ is a Banach space.
:::

:::{prf:proof}
Let $(K_n)$ be a sequence in $\mathcal{C}(X)$ that converges to $L\in\mathcal{K}(X)$, and let $r_n=d_H(K_n,L)$. Let $x,y\in L$, $0\le t\le1$, and $z=(1-t)x+ty$. By {prf:ref}`prop-hausdorff-distance`(1) there are $x_n,y_n\in K_n$ with $\|x-x_n\|\le r_n$ and $\|y-y_n\|\le r_n$. The point $z_n=(1-t)x_n+ty_n$ belongs to $K_n$, and
$\|z-z_n\|\le r_n$. The distance of $z_n$ from $L$ is at most $r_n$, so the distance of $z$ from $L$ is at most $2r_n$ for every $n$. Since $r_n\to0$ and $L$ is closed, $z\in L$. So $L$ is convex.

If $X$ is a Banach space, then $\mathcal{K}(X)$ is complete by {prf:ref}`thm-hausdorff-metric-complete`(2), and closed subsets of complete metric spaces are complete ({prf:ref}`prop-complete-subspaces`).

Conversely, let $\mathcal{C}(X)$ be complete, and let $(x_n)$ be a Cauchy sequence in $X$. Since $d_H(\{x\},\{y\})=\|x-y\|$, the sequence of the convex bodies $\{x_n\}$ converges to some $K\in\mathcal{C}(X)$. For $x\in K$ we have $\|x-x_n\|\le d_H(K,\{x_n\})$, and so $x_n\to x$.
:::

:::{prf:theorem} Blaschke's selection theorem
:label: thm-blaschke-selection-theorem

Let $X$ have finite dimension. Every sequence of convex bodies in $X$ that are contained in a fixed ball has a subsequence that converges to a convex body in the Hausdorff metric. Equivalently, every closed and bounded subset of the metric space $\mathcal{C}(X)$ is compact.
:::

:::{prf:proof}
Let $(K_n)$ be a sequence of convex bodies in the ball $Y=rB_X$. Since all norms on $X$ are equivalent ({prf:ref}`thm-finite-dimensional-norms`), the ball $Y$ is compact by {prf:ref}`thm-heine-borel`. So the space $\mathcal{K}(Y)$ is compact ({prf:ref}`thm-hausdorff-metric-compact`(3)), and a subsequence of $(K_n)$ converges
to a nonempty compact set $L\subseteq Y$. By {prf:ref}`thm-completeness-of-the-space-of-convex-bodies` the set $L$ is a convex body.

If all distances $d_H(K_n,K_1)$ are at most $\rho$, then $K_n\subseteq K_1+\rho B_X$ by {prf:ref}`prop-hausdorff-distance-of-convex-bodies`(1), so all $K_n$ are contained in a fixed ball. Conversely, convex bodies in a fixed ball have bounded distances from each other. So the two assertions are equivalent, because a metric space is compact if
and only if every sequence in it has a convergent subsequence ({prf:ref}`thm-compact-metric-spaces`).
:::

For the next theorem let $X^*$ be the dual space of $X$ and $B_{X^*}$ its closed unit ball. Let $Y$ be the Banach space of all bounded continuous real functions on the metric space $B_{X^*}$, with the supremum norm.

:::{prf:theorem} Embedding of the space of convex bodies
:label: thm-embedding-of-the-space-of-convex-bodies

For $K\in\mathcal{C}(X)$ and $f\in B_{X^*}$ let $h_K(f)=\max_{x\in K}f(x)$. Then $h_K\in Y$. For all $K,L\in\mathcal{C}(X)$ and $a\ge0$ we have

$$
h_{K+L}=h_K+h_L,\qquad h_{aK}=ah_K,\qquad \|h_K-h_L\|=d_H(K,L),
$$

and $K\subseteq L$ if and only if $h_K\le h_L$. So $K\mapsto h_K$ is an isometric map from $\mathcal{C}(X)$ onto a convex cone in the Banach space $Y$. This cone is closed in $Y$ if and only if $X$ is a Banach space.
:::

:::{prf:proof}
Let $m=\max_{x\in K}\|x\|$. Then $|h_K(f)|\le m$ and $|h_K(f)-h_K(g)|\le m\|f-g\|$ for $f,g\in B_{X^*}$, so $h_K\in Y$. The first two formulas follow from $f(x+y)=f(x)+f(y)$ and $f(ax)=af(x)$.

Let $s\ge0$. We show that $K\subseteq L+sB_X$ if and only if $h_K\le h_L+s$. If $x=y+sz$ with $y\in L$ and $z\in B_X$, then $f(x)\le h_L(f)+s$ for all $f\in B_{X^*}$. Conversely, suppose that some $x\in K$ does not belong to the closed convex set $L+sB_X$. By {prf:ref}`thm-locally-convex-separation`(2) there are $f\in X^*$ and
$\beta\in\mathbb{R}$ with $f(x)>\beta$ and $f(y+sz)\le\beta$ for all $y\in L$ and $z\in B_X$. Here $f\ne0$, and we may assume that $\|f\|=1$. The supremum of $f(y+sz)$ over all $y$ and $z$ is $h_L(f)+s$. So $h_K(f)\ge f(x)>h_L(f)+s$.

For $s=0$ this shows that $K\subseteq L$ if and only if $h_K\le h_L$. By {prf:ref}`prop-hausdorff-distance-of-convex-bodies`(1) we have $d_H(K,L)\le s$ if and only if $h_K\le h_L+s$ and $h_L\le h_K+s$, that is, $\|h_K-h_L\|\le s$. This is the distance formula.

The image of $\mathcal{C}(X)$ contains $0=h_{\{0\}}$, sums, and nonnegative multiples of its elements, so it is a convex cone. Since $Y$ is complete, the image is closed if and only if it is complete ({prf:ref}`prop-complete-subspaces`). It is isometric to $\mathcal{C}(X)$, and so the last assertion follows from {prf:ref}`thm-completeness-of-the-space-of-convex-bodies`.
:::

% history

The distance that is now called the Hausdorff distance is in Hausdorff's book of 1914 (Chapter VIII, §6, p. 293 of {cite}`Hausdorff1914`). The selection theorem bears the name of Blaschke. The proof in the book of Artstein-Avidan, Giannopoulos, and Milman selects subsequences by means of coverings with small balls and intersects suitable neighbourhoods of the
sets (Theorem A.4.1, pp. 384–385 of {cite}`ArtsteinAvidanGiannopoulosMilman2015`). Here the theorem is deduced from the compactness of the space of all nonempty compact subsets of a compact metric space.

Beer ascribes the cancellation law to Rådström and the embedding theorem to Hörmander, and he proves both for normed spaces; his proof of the cancellation law uses continuous linear forms (Theorem 3.2.9, p. 89, and Theorem 7.4.1, p. 257 of {cite}`Beer1993`). The proof given here needs no linear forms, and it holds in all topological vector spaces.
In $\mathbb{R}^n$ both facts are consequences of the description of convex bodies by their support functions (Lemma A.3.2 and Corollary A.3.3, pp. 382–383 of {cite}`ArtsteinAvidanGiannopoulosMilman2015`).

The topological space $\mathcal{C}(X)$ is known for every Banach space $X$. Nadler, Quinn, and Stavrakas proved in 1979 that for $n>1$ the space $\mathcal{C}(\mathbb{R}^n)$ is homeomorphic to the Hilbert cube without one point (Theorem 7.3, p. 460 of {cite}`NadlerQuinnStavrakas1979`). Sakai proved in 2008 that $\mathcal{C}(X)$ is homeomorphic to a Hilbert space
if $X$ has infinite dimension (pp. 289–290 of {cite}`Sakai2008`).

% formalisation-note

Convex bodies are formalised in Mathlib, in `Mathlib/Analysis/Convex/Body.lean` (by Paul A. Reichert), with their sums and multiples, the Hausdorff metric, and the intersections of dilations. The cancellation law, Blaschke's selection theorem, and the embedding theorem are not in that file.
