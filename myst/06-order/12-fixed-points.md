(sec-complete-lattice-fixed-points)=
# Fixed points on complete lattices

The least fixed point of a monotone self-map of a complete lattice is the infimum of the elements that the map sends downwards, and the greatest fixed point is the supremum of the elements that it sends upwards. The set of all fixed points is itself a complete lattice. When the map preserves suprema of monotone sequences, the least fixed point is the supremum of the iterates that start at the least element.

For example, on the set of the subsets of $\mathbb{Z}$, ordered by inclusion, the map that sends $A$ to $\{0\}\cup\{n+2\colon n\in A\}$ is monotone. Its least fixed point is the set of the nonnegative even integers, which is the union of the iterates $\emptyset$, $\{0\}$, $\{0,2\}$, $\{0,2,4\}$, and so on. Its greatest fixed point is $\mathbb{Z}$.

This page contains the following statements.

* {prf:ref}`def-least-fixed-point`: the least fixed point.
* {prf:ref}`def-greatest-fixed-point`: the greatest fixed point.
* {prf:ref}`thm-knaster-tarski`: the Knaster–Tarski theorem.
* {prf:ref}`thm-kleene-fixed-point`: Kleene's fixed point theorem.
* {prf:ref}`cor-greatest-fixed-point-iterates`: the greatest fixed point by iteration.

Complete lattices are those of {prf:ref}`def-lattice`, and monotone maps those of {prf:ref}`def-monotone-map`. In a complete lattice every subset, including the empty set, has a least upper bound and a greatest lower bound. Every element is an upper bound of the empty set, so $0=\bigvee\emptyset$ is the least element, and every element is a lower bound of the empty set, so $1=\bigwedge\emptyset$ is the greatest element. These are the elements $\bot$ and $\top$ of {prf:ref}`def-transfinite-iteration`. A *lower bound* of a subset $A$ is an element $v$ with $v\leq a$ for every $a\in A$, and a greatest lower bound is a lower bound which is greater than or equal to every lower bound. {prf:ref}`thm-fixed-points-iteration` obtains the least and the greatest fixed point of a monotone self-map by transfinite iteration from $0$ and from $1$, with no hypothesis of continuity. The existence of a least fixed point is called the Knaster–Tarski theorem there; here the name stands for the stronger statement that the fixed points form a complete lattice.

The *opposite* of a partially ordered set $P$ is the same set, ordered by declaring $x\leq^{\mathrm{op}}y$ if and only if $y\leq x$.

:::{prf:definition} Least fixed point
:label: def-least-fixed-point

Let $L$ be a complete lattice and let $f\colon L\to L$ be monotone. A *fixed point* of $f$ is an element $a\in L$ with $f(a)=a$. An element $a\in L$ is a *pre-fixed point* of $f$ when $f(a)\leq a$, and a *post-fixed point* when $a\leq f(a)$. The *least fixed point* of $f$ is

$$
\operatorname{lfp}(f)=\bigwedge\{a\in L:f(a)\leq a\}.
$$

This element is a fixed point of $f$, and it is the least one. The two names are also used with the inequalities reversed; the meaning here is the one just given.
:::

:::{prf:proof}
Let $S=\{a\in L:f(a)\leq a\}$ and $\ell=\bigwedge S$. If $a\in S$, then $\ell\leq a$, so $f(\ell)\leq f(a)\leq a$. Thus $f(\ell)$ is a lower bound of $S$, and $f(\ell)\leq\ell$. In particular $\ell\in S$. Monotonicity then gives $f(f(\ell))\leq f(\ell)$, so $f(\ell)\in S$ and therefore $\ell\leq f(\ell)$. Hence $f(\ell)=\ell$. Every fixed point lies in $S$, so $\ell$ is less than or equal to every fixed point.
:::

:::{prf:definition} Greatest fixed point
:label: def-greatest-fixed-point

Let $L$ be a complete lattice and let $f\colon L\to L$ be monotone. The *greatest fixed point* of $f$ is

$$
\operatorname{gfp}(f)=\bigvee\{a\in L:a\leq f(a)\}.
$$

This element is a fixed point of $f$, and it is the greatest one.
:::

:::{prf:proof}
Let $M$ be the opposite of $L$, so $x\leq^{\mathrm{op}}y$ means $y\leq x$. Let $S\subseteq L$. An element $m$ is a lower bound of $S$ in $L$ if and only if it is an upper bound of $S$ in $M$, because $m\leq s$ if and only if $s\leq^{\mathrm{op}}m$. If $m$ is the greatest lower bound of $S$ in $L$ and $m'$ is an upper bound of $S$ in $M$, then $m'$ is a lower bound of $S$ in $L$, so $m'\leq m$, that is $m\leq^{\mathrm{op}}m'$. Thus a greatest lower bound in $L$ is a least upper bound in $M$. The opposite of $M$ is $L$, so the same argument says that a greatest lower bound in $M$ is a least upper bound in $L$. Every subset of $L$ has a greatest lower bound, by {prf:ref}`def-lattice`, and therefore every subset of $M$ has a least upper bound. {prf:ref}`def-lattice` then says that $M$ is a complete lattice. If $x\leq^{\mathrm{op}}y$, then $y\leq x$, so $f(y)\leq f(x)$, that is $f(x)\leq^{\mathrm{op}}f(y)$: the map $f$ is monotone on $M$. One has $f(a)\leq^{\mathrm{op}}a$ if and only if $a\leq f(a)$. The sets $\{a:f(a)\leq^{\mathrm{op}}a\}$ and $\{a:a\leq f(a)\}$ are therefore equal, and the greatest lower bound of that set in $M$ is its least upper bound in $L$, namely $\operatorname{gfp}(f)$. By {prf:ref}`def-least-fixed-point`, applied in $M$, this element is a fixed point of $f$, and it is the least fixed point of $f$ in $M$. The order of $M$ reverses that of $L$, so it is the greatest fixed point of $f$ in $L$.
:::

:::{prf:theorem} Knaster–Tarski theorem
:label: thm-knaster-tarski

Let $L$ be a complete lattice and let $f\colon L\to L$ be monotone. Let $\operatorname{Fix}(f)=\{x\in L:f(x)=x\}$, ordered by the order of $L$. Then $\operatorname{Fix}(f)$ is a complete lattice. Its least element is $\operatorname{lfp}(f)$ and its greatest element is $\operatorname{gfp}(f)$.
:::

:::{prf:proof}
The relation induced on $\operatorname{Fix}(f)$ is a partial order. By {prf:ref}`def-least-fixed-point` and {prf:ref}`def-greatest-fixed-point`, $\operatorname{lfp}(f)$ and $\operatorname{gfp}(f)$ lie in $\operatorname{Fix}(f)$ and are its least and greatest elements.

Let $Y\subseteq\operatorname{Fix}(f)$ and let $a=\bigvee Y$, the least upper bound in $L$. Define $g\colon L\to L$ by $g(x)=a\vee f(x)$. If $x\leq y$, then $f(x)\leq f(y)$, so $g(x)\leq g(y)$: the map $g$ is monotone. Let $b=\operatorname{lfp}(g)$. Then $b=a\vee f(b)$, so $a\leq b$ and $f(b)\leq b$. Every $y\in Y$ satisfies $y=f(y)\leq f(a)$, because $y\leq a$. Hence $a\leq f(a)$. Since $a\leq b$, one has $f(a)\leq f(b)$, and therefore $a\leq f(b)$. Combined with $f(b)\leq b$ this gives $b=a\vee f(b)=f(b)$. So $b\in\operatorname{Fix}(f)$, and $b$ is an upper bound of $Y$. If $c\in\operatorname{Fix}(f)$ is another upper bound of $Y$, then $a\leq c$, and $g(c)=a\vee f(c)=a\vee c=c$. Thus $c$ is a pre-fixed point of $g$, and $b=\operatorname{lfp}(g)\leq c$. Therefore $b$ is the least upper bound of $Y$ in $\operatorname{Fix}(f)$.

It remains to produce greatest lower bounds. Let $M$ be the opposite of $L$, as in the proof of {prf:ref}`def-greatest-fixed-point`: it is a complete lattice, and $f$ is monotone on $M$. The fixed points are the same set. Applying the preceding paragraph in $M$ produces the least upper bound of $Y$ among the fixed points for the order of $M$, and that element is a greatest lower bound of $Y$ in $\operatorname{Fix}(f)$. Any two elements of $\operatorname{Fix}(f)$ therefore have a join and a meet, and every subset has a least upper bound, so $\operatorname{Fix}(f)$ is a complete lattice.
:::

:::{prf:theorem} Kleene's fixed point theorem
:label: thm-kleene-fixed-point

Let $L$ be a complete lattice and let $f\colon L\to L$ be monotone. Suppose that $f$ preserves the least upper bounds of monotone sequences: whenever $(x_n)_{n\geq 0}$ is a sequence in $L$ with $x_n\leq x_{n+1}$ for every integer $n\geq 0$,

$$
f\Bigl(\bigvee_{n\geq 0}x_n\Bigr)=\bigvee_{n\geq 0}f(x_n).
$$

A monotone self-map with this property is called *$\omega$-Scott continuous*. Write $f^{0}(x)=x$ and $f^{n+1}(x)=f(f^{n}(x))$ for $n\geq 0$. Then

$$
\operatorname{lfp}(f)=\bigvee_{n\geq 0}f^{n}(0).
$$
:::

:::{prf:proof}
The element $0=\bigvee\emptyset$ is the least element of $L$, because every element of $L$ is an upper bound of the empty set. Let $x_n=f^{n}(0)$. Then $x_0=0\leq f(0)=x_1$. If $x_n\leq x_{n+1}$, monotonicity gives $x_{n+1}=f(x_n)\leq f(x_{n+1})=x_{n+2}$. By induction, $x_n\leq x_{n+1}$ for every $n\geq 0$. Let $s=\bigvee_{n\geq 0}x_n$. The hypothesis yields

$$
f(s)=\bigvee_{n\geq 0}f(x_n)=\bigvee_{n\geq 0}x_{n+1}.
$$

The elements $x_{n+1}$ are $x_1,x_2,\dots$. Since $x_0=0\leq x_1$, an element is an upper bound of $\{x_n:n\geq 0\}$ if and only if it is an upper bound of $\{x_n:n\geq 1\}$. Thus $\bigvee_{n\geq 0}x_{n+1}=s$, and $f(s)=s$.

By {prf:ref}`def-least-fixed-point`, $\operatorname{lfp}(f)\leq s$, because $s$ is a fixed point. In the other direction, $x_0=0\leq\operatorname{lfp}(f)$. If $x_n\leq\operatorname{lfp}(f)$, then $x_{n+1}=f(x_n)\leq f(\operatorname{lfp}(f))=\operatorname{lfp}(f)$. By induction every $x_n$ is at most $\operatorname{lfp}(f)$, so $s\leq\operatorname{lfp}(f)$. Therefore $s=\operatorname{lfp}(f)$.
:::

:::{prf:corollary} Greatest fixed point by iteration
:label: cor-greatest-fixed-point-iterates

Let $L$ be a complete lattice and let $f\colon L\to L$ be monotone. Suppose that $f$ preserves the greatest lower bounds of antitone sequences: whenever $(x_n)_{n\geq 0}$ is a sequence in $L$ with $x_{n+1}\leq x_n$ for every integer $n\geq 0$,

$$
f\Bigl(\bigwedge_{n\geq 0}x_n\Bigr)=\bigwedge_{n\geq 0}f(x_n).
$$

The iterates $f^{n}$ are those of {prf:ref}`thm-kleene-fixed-point`. Then

$$
\operatorname{gfp}(f)=\bigwedge_{n\geq 0}f^{n}(1).
$$
:::

:::{prf:proof}
Let $M$ be the opposite of $L$. As in the proof of {prf:ref}`def-greatest-fixed-point`, $M$ is a complete lattice and $f$ is monotone on $M$. The least element of $M$ is $1$, and the least upper bound in $M$ of a subset is its greatest lower bound in $L$. A sequence which is monotone in $M$ is antitone in $L$, and the hypothesis says that $f$ preserves its least upper bound in $M$. Thus $f$ is $\omega$-Scott continuous as a self-map of $M$. {prf:ref}`thm-kleene-fixed-point`, applied in $M$, gives

$$
\operatorname{lfp}_{M}(f)=\bigvee^{\mathrm{op}}_{n\geq 0}f^{n}(1)=\bigwedge_{n\geq 0}f^{n}(1),
$$

where $\bigvee^{\mathrm{op}}$ denotes the least upper bound in $M$. The same comparison of orders as in the proof of {prf:ref}`def-greatest-fixed-point` shows that the least fixed point of $f$ in $M$ is $\operatorname{gfp}(f)$.
:::

% history

In 1927 Knaster and Tarski proved that every map from the family of all subsets of a set to itself that is increasing
for the inclusion has a fixed point (Footnote 2, p. 286 of {cite}`Tarski1955`); Knaster published the theorem in 1928
{cite:p}`Knaster1928`. Tarski found the generalisation to complete lattices in 1939 and published it in 1955
(Footnote 2, p. 286 of {cite}`Tarski1955`). An essential part of it had appeared before 1955 in the book of Birkhoff on
lattices, as Tarski says in the same footnote.

Tarski's theorem says that the fixed points of an increasing self-map $f$ of a complete lattice form a nonempty complete
lattice, that their join is the join of the elements $x$ with $f(x)\geq x$, and that their meet is the meet of the
elements $x$ with $f(x)\leq x$ (Theorem 1, pp. 286–288 of {cite}`Tarski1955`). {prf:ref}`def-least-fixed-point`,
{prf:ref}`def-greatest-fixed-point`, and {prf:ref}`thm-knaster-tarski` come from there. To find the least upper bound of a set
$Y$ of fixed points, Tarski restricts $f$ to the elements above the join $a$ of $Y$; the proof given here applies the
existence of a least fixed point to the map $x\mapsto a\vee f(x)$ on the whole lattice instead. The least and the
greatest fixed points are obtained by transfinite iteration in {prf:ref}`thm-fixed-points-iteration`.

The iteration of {prf:ref}`thm-kleene-fixed-point` comes from the theory of computable functions. In his book of
1952, Kleene obtains the least solution of a recursive equation as the limit of the partial functions that arise from the
completely undefined function by repeated application of a partial recursive functional; he calls this the first
recursion theorem (Section 66, Theorem XXVI, pp. 348–349 of {cite}`Kleene1952`). Tarski remarks that, in a countably complete lattice with $0$, the
element $0\vee h(0)\vee h(h(0))\vee\cdots$ is a fixed point of $h$ if $h$ is distributive under countable joins
(p. 305 of {cite}`Tarski1955`). This is the same iteration under a stronger hypothesis: in
{prf:ref}`thm-kleene-fixed-point` only the least upper bounds of monotone sequences have to be preserved. Gierz,
Hofmann, Keimel, Lawson, Mislove, and Scott prove the theorem for Scott continuous self-maps of partially ordered sets
that have a least element and in which every directed set has a least upper bound, and remark that monotone sequences suffice
(Proposition II-2.4, pp. 160–161 of {cite}`GierzEtAl2003`).
{prf:ref}`cor-greatest-fixed-point-iterates` is the same statement for the reverse order.

% formalisation-note

The statements are formalised in Mathlib, in the file `Order/FixedPoints.lean`, by Johannes Hölzl, Kenny Lau, and Yury Kudryashov. The $\omega$-Scott continuous maps are defined in the file `Order/OmegaCompletePartialOrder.lean`, by Simon Hudon and Ira Fesefeldt.
