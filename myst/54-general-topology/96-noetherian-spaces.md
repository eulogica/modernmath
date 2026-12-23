(sec-noetherian-spaces)=
# Noetherian spaces and Krull dimension

A topological space is Noetherian if every descending sequence of closed subsets is stationary. Equivalently, all its subsets are compact ({prf:ref}`thm-noetherian-criteria`). The Hausdorff spaces with this property are the finite discrete spaces, but in algebraic geometry
Noetherian spaces are common: algebraic varieties with the Zariski topology are Noetherian. The main result on this page is that a Noetherian space has only finitely many irreducible components ({prf:ref}`thm-noetherian-decomposition`).

The chains of irreducible closed subsets of a topological space give rise to its Krull dimension, which is the subject of the second part of this page. For Hausdorff spaces it does not contain any information, because it is $0$ or $-\infty$.
Irreducible sets and components are treated on [](#sec-irreducible-spaces), and generic points and sober spaces on [](#sec-sober-spaces). A *compact* space is not assumed to be a Hausdorff space. A sequence $(F_n)_{n\in\mathbb{N}}$ is *stationary* if there
is $m\in\mathbb{N}$ such that $F_n=F_m$ for every $n\ge m$.

:::{prf:definition} Noetherian space
:label: def-noetherian-space

A topological space $X$ is *Noetherian* if every sequence $F_0\supseteq F_1\supseteq F_2\supseteq\cdots$ of closed subsets of $X$ is stationary.
:::

:::{prf:theorem} Characterisations of Noetherian spaces
:label: thm-noetherian-criteria

Let $X$ be a topological space. The following are equivalent:

- (a) $X$ is Noetherian;
- (b) every nonempty set of closed subsets of $X$ has a minimal element with respect to inclusion;
- (c) every nonempty set of open subsets of $X$ has a maximal element with respect to inclusion;
- (d) every subset of $X$ is compact;
- (e) every open subset of $X$ is compact;
- (f) every sequence $U_0\subseteq U_1\subseteq U_2\subseteq\cdots$ of open subsets of $X$ is stationary.

:::

:::{prf:proof}
(a) implies (b). Suppose that a nonempty set $\mathcal{F}$ of closed subsets has no minimal element. Then for every $F\in\mathcal{F}$ there is $F'\in\mathcal{F}$ with $F'\subsetneq F$. So there is a sequence $F_0\supsetneq F_1\supsetneq\cdots$ in $\mathcal{F}$, which is not
stationary.

(b) implies (c). We apply (b) to the set of the complements.

(c) implies (d). Let $A\subseteq X$, and let $(U_i)_{i\in I}$ be a family of open sets with $A\subseteq\bigcup_{i\in I}U_i$. By (c) the set of all unions $\bigcup_{i\in J}U_i$ with $J\subseteq I$ finite has a maximal element $V=\bigcup_{i\in J}U_i$. For every $i\in I$ the set
$V\cup U_i$ is such a union too, so $U_i\subseteq V$. Hence $A\subseteq V$.

Clearly (d) implies (e).

(e) implies (f). The set $U=\bigcup_{n\in\mathbb{N}}U_n$ is open, hence compact. As the sequence is increasing, $U=U_m$ for some $m$. Then $U_n=U_m$ for every $n\ge m$.

(f) implies (a), again by passing to complements.
:::

By (b) and (c), properties of the closed subsets of a Noetherian space can be proved by *Noetherian induction*: a property $P$ holds for all closed subsets if it holds for every closed set $F$ such that $P$ holds for all closed proper subsets of $F$. Otherwise a minimal
element of the set of the closed sets without $P$ would give a contradiction.

:::{prf:proposition} Subspaces, images, unions, and products
:label: prop-noetherian-permanence

1. Every topological space with only finitely many open sets is Noetherian. In particular finite spaces are Noetherian.
1. If $f\colon Y\to X$ is an inducing map and $X$ is Noetherian, then $Y$ is Noetherian. In particular all subspaces of Noetherian spaces are Noetherian.
1. If $f\colon X\to Y$ is continuous and surjective and $X$ is Noetherian, then $Y$ is Noetherian.
1. If a topological space is the union of a finite family of Noetherian subspaces, it is Noetherian.
1. The product of a finite family of Noetherian spaces is Noetherian.

:::

:::{prf:proof}
(1) Every subset is compact, because every open cover of it has only finitely many different members. We apply {prf:ref}`thm-noetherian-criteria`, as in the other parts of the proof.

(2) Let $A\subseteq Y$. Then $f(A)$ is compact, and so $A$ is compact by {prf:ref}`prop-compact-sets`(4).

(3) Let $A\subseteq Y$. Then $f^{-1}(A)$ is compact, and so is its image $A$, by {prf:ref}`prop-compact-sets`(3).

(4) Let $X=X_1\cup\dots\cup X_n$ with Noetherian subspaces $X_k$, and let $A\subseteq X$. Every $A\cap X_k$ is a compact subset of the space $X_k$, hence of $X$ ({prf:ref}`prop-compact-sets`(4)). So $A$ is a finite union of compact sets, and it is compact.

(5) A product of $n+1$ spaces is homeomorphic to the product of the first $n$ of them and the last one, and the product of the empty family has only one point. So by induction it is enough to show that $X\times Y$ is Noetherian if $X$ and $Y$ are. Let $W\subseteq X\times Y$ be open. There is a
family $(U_i\times V_i)_{i\in I}$ with union $W$ such that $U_i\subseteq X$ and $V_i\subseteq Y$ are open. We claim that $W$ is the union of finitely many of these sets.

For closed sets $A\subseteq X$ and $B\subseteq Y$ let $P(A,B)$ be the statement that $W\cap(A\times B)\subseteq\bigcup_{i\in J}(U_i\times V_i)$ for a finite set $J\subseteq I$. Suppose that $P(X,Y)$ is false. By {prf:ref}`thm-noetherian-criteria`(b) there is a minimal closed set $A$ for which
there is a closed set $B$ such that $P(A,B)$ is false, and then there is a minimal $B$ for this $A$. The set $W\cap(A\times B)$ is not empty, so there is $i\in I$ such that $U_i$ meets $A$ and $V_i$ meets $B$. Then $A\setminus U_i$ is a closed proper subset of $A$, and $B\setminus V_i$ is a closed
proper subset of $B$. So $P(A\setminus U_i,B)$ and $P(A,B\setminus V_i)$ hold. Since
$$
A\times B\subseteq(U_i\times V_i)\cup\bigl((A\setminus U_i)\times B\bigr)\cup\bigl(A\times(B\setminus V_i)\bigr),
$$
$P(A,B)$ holds as well. This is a contradiction.

Now let $(W_k)_{k\in K}$ be a family of open subsets of $X\times Y$ with union $W$. We write every $W_k$ as a union of products of open sets. By the claim, $W$ is the union of finitely many of all these products, and so of finitely many of the sets $W_k$. Therefore every open subset of $X\times Y$ is compact.
:::

The product of an infinite family of discrete spaces with two points is not Noetherian. It is an infinite Hausdorff space, and such spaces are not Noetherian by {prf:ref}`cor-noetherian-hausdorff`.

:::{prf:theorem} Decomposition of Noetherian spaces
:label: thm-noetherian-decomposition

Let $X$ be a Noetherian space.

1. Every closed subset of $X$ is the union of a finite set of irreducible closed subsets.
1. Let $F\subseteq X$ be closed. There is exactly one finite set $\mathcal{F}$ of irreducible closed subsets of $X$ such that $F=\bigcup\mathcal{F}$ and no element of $\mathcal{F}$ is contained in another one. Its elements are the irreducible components of the subspace $F$.
1. The space $X$ has only finitely many irreducible components, and each of them contains a nonempty open subset of $X$.
1. The space $X$ has only finitely many connected components, and they are open.

:::

:::{prf:proof}
(1) Suppose that the claim is false. By {prf:ref}`thm-noetherian-criteria`(b) there is a minimal closed set $F$ that is not the union of a finite set of irreducible closed sets. Then $F$ is not empty and not irreducible. By {prf:ref}`prop-irreducible-criteria`(d) we have $F=F_1\cup F_2$ with closed
proper subsets $F_1$ and $F_2$ of $F$. These are finite unions of irreducible closed sets, and so is $F$, a contradiction.

(2) By (1) there is a finite set $\mathcal{G}$ of irreducible closed sets with $F=\bigcup\mathcal{G}$. The set $\mathcal{F}$ of the maximal elements of $\mathcal{G}$ has the required properties. The uniqueness and the last claim follow from {prf:ref}`thm-irreducible-components`(4) for the space $F$.

(3) The first claim is (2) for $F=X$. The second one is {prf:ref}`prop-finitely-many-components`(2).

(4) The space $X$ is the union of its finitely many irreducible components, and each of them is contained in a connected component by {prf:ref}`thm-irreducible-components`(3). So there are only finitely many connected components. They are closed and form a partition of $X$ ({prf:ref}`prop-connected-components`).
Hence the complement of each of them is closed.
:::

:::{prf:corollary} Noetherian Hausdorff spaces
:label: cor-noetherian-hausdorff

Every Noetherian space that is quasi-sober and a $T_1$ space is finite and discrete. In particular a Hausdorff space is Noetherian if and only if it is finite.
:::

:::{prf:proof}
Let $X$ be such a space. It is the union of finitely many irreducible closed sets. Each of them is the closure of a point, so it has only one point because $X$ is a $T_1$ space. Hence $X$ is finite, and finite $T_1$ spaces are discrete ({prf:ref}`prop-t1-spaces`(1)). Hausdorff spaces are sober
({prf:ref}`prop-sober-separation`) and $T_1$ spaces, and finite spaces are Noetherian by {prf:ref}`prop-noetherian-permanence`(1).
:::

:::{prf:definition} Krull dimension
:label: def-krull-dimension

Let $X$ be a topological space. A *chain of irreducible closed subsets* of $X$ of *length* $n\in\mathbb{N}$ is a sequence $Z_0\subsetneq Z_1\subsetneq\dots\subsetneq Z_n$ of irreducible closed subsets of $X$. The *Krull dimension* $\dim X$ of $X$ is the supremum of the lengths of these chains in
$\{-\infty\}\cup\mathbb{N}\cup\{\infty\}$. So $\dim X=-\infty$ if and only if $X$ is empty.
:::

The Krull dimension differs from the dimensions that are used for metrisable spaces. For example, the Krull dimension of $\mathbb{R}^n$ is $0$ for every $n$, by {prf:ref}`prop-krull-dimension-zero`.

:::{prf:proposition} Properties of the Krull dimension
:label: prop-krull-dimension

Let $X$ be a topological space.

1. If $f\colon Y\to X$ is an inducing map, then $\dim Y\le\dim X$. In particular $\dim Y\le\dim X$ for every subspace $Y$ of $X$, and homeomorphic spaces have the same Krull dimension.
1. If $X$ is the union of a family $(U_i)_{i\in I}$ of open sets, then $\dim X=\sup_{i\in I}\dim U_i$.
1. If $X$ is the union of a finite family $(F_i)_{i\in I}$ of closed sets, then $\dim X=\max_{i\in I}\dim F_i$, where the maximum of the empty family is $-\infty$.
1. The Krull dimension of $X$ is the supremum of the Krull dimensions of its irreducible components.

:::

:::{prf:proof}
(1) Let $Z_0\subsetneq\dots\subsetneq Z_n$ be a chain of irreducible closed subsets of $Y$. The sets $\overline{f(Z_k)}$ are irreducible by {prf:ref}`prop-irreducible-images`(1) and {prf:ref}`prop-irreducible-closure`(1). Since $f$ is inducing, $f^{-1}(\overline{f(Z_k)})=\overline{Z_k}=Z_k$
({prf:ref}`prop-embeddings`(1)). So these sets are different from each other, and they form a chain of length $n$ in $X$.

(2) By (1) we have $\dim U_i\le\dim X$. Let $Z_0\subsetneq\dots\subsetneq Z_n$ be a chain of irreducible closed subsets of $X$. There is $i\in I$ such that $U_i$ meets $Z_0$. By {prf:ref}`prop-irreducible-closure`(3) the sets $Z_k\cap U_i$ form a chain of irreducible closed subsets of $U_i$ of the same length.

(3) Again $\dim F_i\le\dim X$. Let $Z_0\subsetneq\dots\subsetneq Z_n$ be a chain of irreducible closed subsets of $X$. By {prf:ref}`prop-irreducible-criteria`(c) there is $i\in I$ with $Z_n\subseteq F_i$. So this is a chain of irreducible closed subsets of $F_i$.

(4) The last set of every chain of irreducible closed subsets of $X$ is contained in an irreducible component of $X$, by {prf:ref}`thm-irreducible-components`(1). The other inequality is (1).
:::

:::{prf:proposition} Krull dimension zero
:label: prop-krull-dimension-zero

Let $X$ be a topological space. If $\dim X\le0$, then $X$ is an $R_0$ space. The converse holds if $X$ is quasi-sober. In particular the Krull dimension of every nonempty Hausdorff space is $0$.
:::

:::{prf:proof}
Suppose that $\dim X\le0$, and let $x\rightsquigarrow y$. Then $\overline{\{y\}}\subseteq\overline{\{x\}}$ ({prf:ref}`prop-specialisation-criteria`(1)). Both sets are irreducible and closed, so they are equal. Hence $y\rightsquigarrow x$, and $X$ is an $R_0$ space.

Now let $X$ be a quasi-sober $R_0$ space, and let $Z\subseteq W$ be irreducible closed sets. There are $x,y\in X$ with $Z=\overline{\{x\}}$ and $W=\overline{\{y\}}$. Then $y\rightsquigarrow x$, so $x\rightsquigarrow y$ and $W\subseteq Z$. Hence there is no chain of length $1$.

Hausdorff spaces are sober by {prf:ref}`prop-sober-separation`, and they are $R_0$ spaces by {prf:ref}`prop-hausdorff-hierarchy`.
:::

:::{prf:proposition} Krull dimension and specialisation
:label: prop-krull-dimension-sober

Let $X$ be a nonempty sober space. Then $\dim X$ is the supremum of all $n\in\mathbb{N}$ for which there are distinct points $x_0,\dots,x_n\in X$ with $x_n\rightsquigarrow x_{n-1}\rightsquigarrow\dots\rightsquigarrow x_0$.
:::

:::{prf:proof}
By {prf:ref}`prop-sober-criteria`(1) the map $x\mapsto\overline{\{x\}}$ is a bijection from $X$ onto the set of the irreducible closed subsets of $X$, and $x\rightsquigarrow y$ if and only if $\overline{\{y\}}\subseteq\overline{\{x\}}$. So the chains of irreducible closed subsets of length $n$ correspond to
the sequences in the claim. The points of such a sequence are distinct if and only if consecutive ones are distinct, because $\rightsquigarrow$ is a partial order on $X$.
:::

:::{prf:example} Noetherian spaces
:label: ex-noetherian-spaces

1. Let $X$ be an infinite set with the cofinite topology. A descending sequence of closed sets is stationary, because all of its members are equal to $X$ or almost all of them are finite. So $X$ is Noetherian. Its irreducible closed subsets are the sets with one point and $X$, and $\dim X=1$.
1. The closed subsets of $\mathbb{N}$ with the upper set topology are $\emptyset$, the sets $\{0,\dots,n\}$ with $n\in\mathbb{N}$, and $\mathbb{N}$. So this space is Noetherian. All its nonempty closed subsets are irreducible, and $\dim\mathbb{N}=\infty$. Hence the Krull dimension of a Noetherian space can be infinite.
1. The Sierpi\'nski space has Krull dimension $1$. The space $\{0,\dots,n\}$ with the upper set topology is a finite space of Krull dimension $n$.

:::

:::{prf:definition} Codimension
:label: def-codimension

Let $X$ be a topological space and $Y$ an irreducible closed subset of $X$. The *codimension* $\operatorname{codim}(Y,X)$ of $Y$ in $X$ is the supremum in $\mathbb{N}\cup\{\infty\}$ of the lengths of the chains $Y=Z_0\subsetneq Z_1\subsetneq\dots\subsetneq Z_n$ of irreducible closed subsets of $X$ that begin with $Y$.
:::

:::{prf:proposition} Properties of the codimension
:label: prop-codimension

Let $X$ be a topological space and $Y\subseteq X$ an irreducible closed set.

1. $\operatorname{codim}(Y,X)=0$ if and only if $Y$ is an irreducible component of $X$.
1. $\dim Y+\operatorname{codim}(Y,X)\le\dim X$.
1. If $U\subseteq X$ is an open set that meets $Y$, then $\operatorname{codim}(Y\cap U,U)=\operatorname{codim}(Y,X)$.
1. Suppose that $X$ is irreducible, and let $F\neq X$ be a closed subset of $X$. If $Y\subseteq F$ and $\operatorname{codim}(Y,X)=1$, then $Y$ is an irreducible component of $F$. In particular, if the subspace $F$ is Noetherian, only finitely many irreducible closed sets $Y\subseteq F$ have codimension $1$ in $X$.

:::

:::{prf:proof}
(1) The codimension of $Y$ is $0$ if and only if $Y$ is maximal among the irreducible closed subsets of $X$. By {prf:ref}`thm-irreducible-components`(2) these maximal sets are the irreducible components.

(2) Let $Y_0\subsetneq\dots\subsetneq Y_m$ be a chain of irreducible closed subsets of $Y$, and let $Y=Z_0\subsetneq\dots\subsetneq Z_n$ be a chain in $X$. Then $Y_m\subseteq Y$, and so $Y_0\subsetneq\dots\subsetneq Y_{m-1}\subsetneq Z_0\subsetneq\dots\subsetneq Z_n$ is a chain of length $m+n$ in $X$.

(3) By {prf:ref}`prop-irreducible-closure`(3) the chains of irreducible closed subsets of $X$ that begin with $Y$ correspond to the chains of irreducible closed subsets of $U$ that begin with $Y\cap U$.

(4) By {prf:ref}`thm-irreducible-components`(1) there is an irreducible component $Z$ of $F$ with $Y\subseteq Z$. The set $Z$ is closed in $X$, and $Z\neq X$. If $Y\neq Z$, then $Y\subsetneq Z\subsetneq X$ is a chain of length $2$, and the codimension of $Y$ is not $1$. So $Y=Z$. The last claim follows from
{prf:ref}`thm-noetherian-decomposition`(3) for the space $F$.
:::

% history

In his paper on coherent algebraic sheaves, of 1955, Serre considered the topological spaces with
the condition that descending sequences of closed subsets are stationary, called condition (A)
there. He proved that they are compact, that the condition passes to subspaces and to finite
unions, and that such a space is in exactly one way a finite union of irreducible closed subsets
none of which contains another (no. 30 of {cite}`Serre1955`). Two years later Grothendieck called
these spaces *espaces de Zariski*. He defined their *dimension combinatoire* by chains of
irreducible closed subsets, proved that the cohomology of abelian sheaves vanishes above this
dimension, and remarked that well-ordered sets give examples of infinite dimension (Section 3.6 of
{cite}`Grothendieck1957`). The adjective *noethérien* and the principle of Noetherian induction
are in the first part of the *\'Eléments de géométrie algébrique* (Chapitre 0, 2.2 of
{cite}`EGAI`). The characterisation by compact subsets is also an exercise in the book of Atiyah
and Macdonald (Chapter 6, Exercise 6 of {cite}`AtiyahMacdonald1969`). The statement on finite
products is in Goubault-Larrecq's book, with a proof that uses sobrifications (Proposition 9.7.18
of {cite}`GoubaultLarrecq2013`). The Krull dimension and the codimension are treated in the Stacks
Project (Tags 0054 and 02I0 of {cite}`StacksProject`).

% formalisation-note

Noetherian spaces and the Krull dimension are formalised in Mathlib, in the files `NoetherianSpace.lean` (by Andrew Yang) and `KrullDimension.lean` (by Jujian Zhang, Fangming Li, and Alessandro D'Angelo) of the folder `Topology`. The codimension appears there as the coheight of a point in the
specialisation order. The statement on finite products, the values of the Krull dimension for covers, and the characterisation of dimension zero are not in Mathlib.
