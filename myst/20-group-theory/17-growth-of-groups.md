(sec-growth-of-groups)=
# Growth of groups

The growth function of a finitely generated group counts the elements that are represented by words of length at most $n$. Its values depend on the generating set, but its rate of growth does not, and this rate is even the same for quasi-isometric groups ({prf:ref}`thm-growth-quasi-isometry`). In the group $\mathbb{Z}^k$ the growth function is a polynomial of degree $k$, and in a free group of rank at least two it grows exponentially.

The page starts with estimates for the powers of a finite subset of a group. The growth rate is then defined as a limit, whose existence follows from Fekete's lemma ({prf:ref}`lem-fekete`). The last part is about subgroups, quotients, and products, and about examples. Word lengths, word metrics, and Cayley graphs are those of [](#sec-cayley-graphs). For subsets $A$ and $B$ of a group we write $AB=\{ab:a\in A,\ b\in B\}$, and $A^n$ is the set of all products of $n$ elements of $A$, with $A^0=\{1\}$. The number of elements of a finite set $A$ is denoted by $|A|$.

## Powers of finite sets

:::{prf:theorem} Powers of finite sets
:label: thm-powers-of-finite-sets

Let $A$ be a finite subset of a group $G$ with $1\in A$, and let $n\ge0$ be an integer. The set $A^n$ is the product set of $n$ copies of $A$ ({prf:ref}`def-sumset`), and $A^0=\{1\}$.

1. If $A^n\ne\langle A\rangle$, then $A^n$ is a proper subset of $A^{n+1}$.
1. If $\langle A\rangle$ is infinite, then $|A^n|<|A^{n+1}|$ and $|A^n|\ge n+1$.
1. Let $N$ be a normal subgroup of $G$, let $\pi\colon G\to G/N$ be the canonical map, and let $m\ge0$ be an integer. Then $|\pi(A^m)|\cdot|A^n\cap N|\le|A^{m+n}|$.
1. If $A=A^{-1}$ and $N$ and $\pi$ are as in (3), then $|A|\le|\pi(A)|\cdot|A^2\cap N|$.

:::

:::{prf:proof}
(1) Since $1\in A$, we have $A^n\subseteq A^{n+1}\subseteq\langle A\rangle$. Suppose that $A^n=A^{n+1}$. By induction $A^m=A^n$ for all $m\ge n$. So the set $B=A^n$ satisfies $BB=A^{2n}=B$, it contains $1$, and it contains $A$, because $A\subseteq A^{n+1}$. For $b\in B$ the injective map $x\mapsto bx$ sends the finite set $B$ to itself, so it is a bijection of $B$. Hence there is an $x\in B$ with $bx=1$, that is, $b^{-1}\in B$. So $B$ is a subgroup that contains $A$, and $A^n=\langle A\rangle$.

(2) The finite set $A^n$ is different from the infinite group $\langle A\rangle$ for every $n$. So the first claim follows from (1), and the second one follows by induction from $|A^0|=1$.

(3) Choose a set $S\subseteq A^m$ that $\pi$ maps bijectively onto $\pi(A^m)$. If $sa=s'a'$ with $s,s'\in S$ and $a,a'\in A^n\cap N$, then $\pi(s)=\pi(s')$, so $s=s'$ and $a=a'$. So the products $sa$ are $|\pi(A^m)|\cdot|A^n\cap N|$ different elements of $A^{m+n}$.

(4) Let $a\in A$. If $b\in A$ satisfies $\pi(b)=\pi(a)$, then $a^{-1}b\in A^2\cap N$. The map $b\mapsto a^{-1}b$ is injective. So every element of $\pi(A)$ is the image of at most $|A^2\cap N|$ elements of $A$.
:::

## The growth function

:::{prf:definition} Growth function
:label: def-growth-function

Let $G$ be a group with a finite generating set $X$. For an integer $n\ge0$ let $B_X(n)=\{g\in G:|g|_X\le n\}$ be the ball of radius $n$ around $1$ for the word metric. The *growth function* of $G$ with respect to $X$ is the function $\gamma_X(n)=|B_X(n)|$.
:::

The balls are finite, since there are only finitely many words of length at most $n$ in a finite set. By {prf:ref}`prop-word-length`(3) all balls of radius $n$ for the word metric have $\gamma_X(n)$ elements, whatever their centres are.

:::{prf:proposition} Properties of the growth function
:label: prop-growth-function

Let $G$ be a group with a finite generating set $X$, and let $m,n\ge0$ be integers.

1. We have $B_X(n)=(X\cup X^{-1}\cup\{1\})^n$. Therefore $B_X(m+n)=B_X(m)B_X(n)$, and $\gamma_X(m+n)\le\gamma_X(m)\,\gamma_X(n)$.
1. We have $\gamma_X(n)\le(2|X|+1)^n$.
1. If $G$ is infinite, then $\gamma_X(n)<\gamma_X(n+1)$ and $\gamma_X(n)\ge n+1$. If $G$ is finite, then $\gamma_X(n)=|G|$ for all sufficiently large $n$.
1. Let $Y$ be another finite generating set of $G$, and let $k\ge0$ be an integer with $|y|_X\le k$ for all $y\in Y$. Then $\gamma_Y(n)\le\gamma_X(kn)$.

:::

:::{prf:proof}
(1) An element is represented by a word of length at most $n$ if and only if it is a product of $n$ elements of $X\cup X^{-1}\cup\{1\}$. The other assertions follow.

(2) This follows from (1), since $X\cup X^{-1}\cup\{1\}$ has at most $2|X|+1$ elements.

(3) The first assertion follows from (1) and {prf:ref}`thm-powers-of-finite-sets`(2). If $G$ is finite, then the lengths of its elements are bounded.

(4) By {prf:ref}`prop-word-length`(5) we have $B_Y(n)\subseteq B_X(kn)$.
:::

By (2) and (3) the growth function of an infinite group is at least linear and at most exponential.

:::{prf:definition} Domination
:label: def-growth-domination

Let $f$ and $g$ be non-decreasing functions from the non-negative integers to the non-negative real numbers. The function $g$ *dominates* $f$, written $f\preccurlyeq g$, if there is an integer $c\ge1$ such that $f(n)\le c\,g(cn)$ for all $n\ge1$. The functions are *equivalent* if each of them dominates the other.
:::

The relation $\preccurlyeq$ is reflexive and transitive. For real numbers $a,b\ge0$ we have $n^a\preccurlyeq n^b$ if and only if $a\le b$. For real numbers $a,b>1$ the functions $a^n$ and $b^n$ are equivalent, and $a^n$ dominates every polynomial with non-negative coefficients, but it is not dominated by one.

:::{prf:theorem} Growth and quasi-isometries
:label: thm-growth-quasi-isometry

Let $G$ and $H$ be groups with finite generating sets $X$ and $Y$.

1. If there is a quasi-isometric embedding of $(G,d_X)$ into $(H,d_Y)$, then $\gamma_X\preccurlyeq\gamma_Y$.
1. If $G$ and $H$ are quasi-isometric, then $\gamma_X$ and $\gamma_Y$ are equivalent. In particular, the growth functions of $G$ with respect to any two finite generating sets are equivalent.

:::

:::{prf:proof}
(1) Let $f\colon G\to H$ be a $(\lambda,\varepsilon)$-quasi-isometric embedding, and let $k\ge\lambda\varepsilon$ and $l\ge\lambda+\varepsilon$ be integers. If $f(g)=f(g')$, then $d_X(g,g')\le\lambda\varepsilon\le k$. So every element of $H$ is the image of at most $\gamma_X(k)$ elements of $G$. Let $n\ge1$. For $g\in B_X(n)$ we have $d_Y(f(1),f(g))\le\lambda n+\varepsilon\le ln$. So $f$ maps $B_X(n)$ into the ball of radius $ln$ around $f(1)$, which has $\gamma_Y(ln)$ elements ({prf:ref}`prop-word-length`(3)), and
$$
\gamma_X(n)\le\gamma_X(k)\,\gamma_Y(ln).
$$
Since $\gamma_Y$ is non-decreasing, the claim follows with $c=\max(\gamma_X(k),l)$.

(2) If there is a quasi-isometry from $G$ to $H$ for some word metrics, then there is one for $d_X$ and $d_Y$, because the word metrics for different finite generating sets are Lipschitz equivalent ({prf:ref}`prop-word-metrics-equivalent`). If $f$ is a quasi-isometry from $G$ to $H$, choose for every $h\in H$ an element $f'(h)\in G$ such that the distance of $f(f'(h))$ and $h$ is at most a constant $C$ that does not depend on $h$. Then $d_Y(h,h')$ and $d_Y\bigl(f(f'(h)),f(f'(h'))\bigr)$ differ by at most $2C$, so $f'$ is a quasi-isometric embedding of $H$ into $G$. Now apply (1) to $f$ and to $f'$. The last assertion is the case of the identity map ({prf:ref}`prop-word-metrics-equivalent`), and it follows also from {prf:ref}`prop-growth-function`(4).
:::

So one can speak of the *growth type* of a finitely generated group, which is the class of its growth functions with respect to this equivalence.

## The growth rate

:::{prf:lemma} Fekete's lemma
:label: lem-fekete

Let $(a_n)_{n\ge1}$ be a sequence of non-negative real numbers with $a_{m+n}\le a_m\,a_n$ for all $m,n\ge1$. Then the sequence $(a_n^{1/n})_{n\ge1}$ converges, and
$$
\lim_{n\to\infty}a_n^{1/n}=\inf_{n\ge1}a_n^{1/n}.
$$
:::

:::{prf:proof}
Let $k\ge1$, and let $M=\max(1,a_1,\dots,a_k)$. For $n\ge k$ write $n=qk+r$ with integers $q\ge1$ and $0\le r<k$. The assumption gives $a_n\le a_k^q\,M$, and hence
$$
a_n^{1/n}\le\bigl(a_k^{1/k}\bigr)^{qk/n}M^{1/n}.
$$
For $n\to\infty$ the numbers $qk/n=1-r/n$ converge to $1$, and $M^{1/n}$ converges to $1$. So $\limsup_{n\to\infty}a_n^{1/n}\le a_k^{1/k}$. This holds for all $k\ge1$, and therefore
$$
\limsup_{n\to\infty}a_n^{1/n}\le\inf_{k\ge1}a_k^{1/k}\le\liminf_{n\to\infty}a_n^{1/n}.
$$
So the limit exists and is equal to the infimum.
:::

If $a_n>0$ for all $n$, the numbers $b_n=\log a_n$ satisfy $b_{m+n}\le b_m+b_n$. The lemma then says that $b_n/n$ converges to the infimum of these quotients, or to $-\infty$ if they are not bounded from below.

:::{prf:definition} Growth rate, exponential and polynomial growth
:label: def-exponential-growth

Let $G$ be a group with a finite generating set $X$. By {prf:ref}`prop-growth-function`(1) and {prf:ref}`lem-fekete` the limit
$$
\omega_X=\lim_{n\to\infty}\gamma_X(n)^{1/n}
$$
exists. It is the *growth rate* of $G$ with respect to $X$, and $1\le\omega_X\le2|X|+1$. The group $G$ has *exponential growth* if $\omega_X>1$ and *subexponential growth* if $\omega_X=1$. It has *polynomial growth* if there are real numbers $C$ and $d$ with $\gamma_X(n)\le C\,n^d$ for all $n\ge1$.
:::

A group of polynomial growth has subexponential growth, because $(Cn^d)^{1/n}$ converges to $1$ if $C>0$. A group of subexponential growth that does not have polynomial growth is said to have *intermediate growth*. The number $\omega_X$ depends on $X$, but the three properties do not.

:::{prf:corollary} Invariance of the growth properties
:label: cor-exponential-growth-invariance

Let $G$ and $H$ be groups with finite generating sets $X$ and $Y$, and suppose that $\gamma_X\preccurlyeq\gamma_Y$. If $\omega_X>1$, then $\omega_Y>1$. If $H$ has polynomial growth with respect to $Y$, then $G$ has polynomial growth with respect to $X$.

In particular, exponential, subexponential, and polynomial growth do not depend on the finite generating set, and quasi-isometric groups agree in these properties.
:::

:::{prf:proof}
Let $c\ge1$ be an integer with $\gamma_X(n)\le c\,\gamma_Y(cn)$ for all $n\ge1$. Then
$$
\gamma_X(n)^{1/n}\le c^{1/n}\bigl(\gamma_Y(cn)^{1/(cn)}\bigr)^c,
$$
and for $n\to\infty$ we get $\omega_X\le\omega_Y^c$. This proves the first claim. If $\gamma_Y(n)\le C\,n^d$ for all $n\ge1$, then $\gamma_X(n)\le c\,C\,c^d\,n^d$, which proves the second one. The last assertion follows from {prf:ref}`thm-growth-quasi-isometry`.
:::

## Subgroups, quotients, and products

:::{prf:proposition} Growth of subgroups, quotients, and products
:label: prop-growth-permanence

Let $G$ and $K$ be finitely generated groups.

1. If $H$ is a finitely generated subgroup of $G$, then every growth function of $G$ dominates every growth function of $H$. If $H$ has finite index in $G$, then $H$ is finitely generated, and the growth functions of $G$ and $H$ are equivalent.
1. If $N$ is a normal subgroup of $G$, then every growth function of $G$ dominates every growth function of $G/N$. If $N$ is finite, the growth functions of $G$ and $G/N$ are equivalent.
1. Let $X$ and $Y$ be finite generating sets of $G$ and $K$. Then $Z=(X\times\{1\})\cup(\{1\}\times Y)$ is a generating set of $G\times K$, and $\gamma_Z(n)\le\gamma_X(n)\,\gamma_Y(n)\le\gamma_Z(2n)$ for all $n\ge0$.

:::

:::{prf:proof}
By {prf:ref}`thm-growth-quasi-isometry`(2) it is enough to prove (1) and (2) for one choice of the finite generating sets.

(1) Let $Y$ be a finite generating set of $H$. Choose a finite generating set $X$ of $G$ that contains $Y$. Then $B_Y(n)\subseteq B_X(n)$, and so $\gamma_Y(n)\le\gamma_X(n)$.

Now let $H$ have finite index in $G$, let $X$ be a finite generating set of $G$ with $X=X^{-1}$, and let $R$ be a finite set with $1\in R$ that contains exactly one element of every coset $Hg$. By {prf:ref}`thm-schreier-lemma` the finite set $Y$ of the elements $rxs^{-1}\in H$ with $r,s\in R$ and $x\in X$ generates $H$. Let $g\in B_X(n)$, and write $g=x_1\cdots x_p$ with $p\le n$ and $x_i\in X$. Let $r_i\in R$ be the element with $Hr_i=Hx_1\cdots x_i$. Then $r_0=1$, the elements $y_i=r_{i-1}x_ir_i^{-1}$ belong to $Y$, and $g=y_1\cdots y_p\,r_p$. So $B_X(n)\subseteq B_Y(n)R$, and $\gamma_X(n)\le|R|\,\gamma_Y(n)$.

(2) Let $\pi\colon G\to G/N$ be the canonical map, and let $X$ be a finite generating set of $G$. Then $\pi(X)$ is a generating set of $G/N$, and $B_{\pi(X)}(n)=\pi(B_X(n))$. So $\gamma_{\pi(X)}(n)\le\gamma_X(n)$. If $N$ is finite, every element of $G/N$ is the image of $|N|$ elements of $G$, and so $\gamma_X(n)\le|N|\,\gamma_{\pi(X)}(n)$.

(3) The elements of $X\times\{1\}$ commute with those of $\{1\}\times Y$. So $|(g,k)|_Z=|g|_X+|k|_Y$ for $g\in G$ and $k\in K$. It follows that $B_Z(n)\subseteq B_X(n)\times B_Y(n)\subseteq B_Z(2n)$.
:::

By {prf:ref}`cor-exponential-growth-invariance`, a group has exponential growth if it has a finitely generated subgroup or a quotient with exponential growth. If a group has polynomial growth, then so do its finitely generated subgroups and its quotients. Between a group and a subgroup of finite index, all three properties of {prf:ref}`def-exponential-growth` pass in both directions.

:::{prf:example} Growth of some groups
:label: ex-growth-of-groups

1. Let $k\ge1$, and let $X$ be the standard basis of $\mathbb{Z}^k$. The length of $(a_1,\dots,a_k)$ is $|a_1|+\dots+|a_k|$. Counting the elements with exactly $i$ non-zero entries gives
   $$
   \gamma_X(n)=\sum_{i=0}^k2^i\binom ki\binom ni.
   $$
   For $k=1$ this is $2n+1$, and for $k=2$ it is $2n^2+2n+1$. The function is a polynomial of degree $k$ in $n$. So $\mathbb{Z}^k$ has polynomial growth, and $\mathbb{Z}^k$ and $\mathbb{Z}^l$ are quasi-isometric only if $k=l$ ({prf:ref}`thm-growth-quasi-isometry`).
1. Let $F$ be a free group with a basis $X$ of $k\ge2$ elements. There are $2k(2k-1)^{i-1}$ reduced words of length $i\ge1$. Therefore
   $$
   \gamma_X(n)=1+\sum_{i=1}^n2k(2k-1)^{i-1}=\frac{k(2k-1)^n-1}{k-1}
   $$
   and $\omega_X=2k-1$. So $F$ has exponential growth. By {prf:ref}`prop-growth-permanence`(1) every finitely generated group that contains a free subgroup of rank $2$ has exponential growth.
1. Let $H$ be the group of the integer matrices
   $$
   [a,b,c]=\begin{pmatrix}1&a&c\\0&1&b\\0&0&1\end{pmatrix},\qquad[a,b,c]\,[a',b',c']=[a+a',\,b+b',\,c+c'+ab'].
   $$
   It is generated by $x=[1,0,0]$ and $y=[0,1,0]$, since $x^py^qx^{-p}y^{-q}=[0,0,pq]$ for all integers $p$ and $q$, and $x^ay^b\,[0,0,c]=[a,b,ab+c]$. If a word of length at most $n$ represents $[a,b,c]$, then $|a|\le n$, $|b|\le n$, and $|c|\le n^2$, because multiplication by $y^{\pm1}$ from the right changes the last entry by $\pm a$. So $\gamma(n)\le(2n+1)^2(2n^2+1)$. Conversely, let $n\ge1$, $0\le a,b<n$, and $0\le c<n^2$, and write $c=nq+r$ with $0\le q,r<n$. Then $x^ay^b\cdot x^ny^qx^{-n}y^{-q}\cdot x^ry\,x^{-r}y^{-1}=[a,b,ab+c]$, and this word has length less than $8n$. So $\gamma(8n)\ge n^4$. The group $H$ has polynomial growth, and its growth functions are equivalent to $n^4$.
1. Let $G$ be the group of maps from $\mathbb{R}$ to $\mathbb{R}$ that is generated by $x(t)=2t$ and $y(t)=t+1$. For $e_0,\dots,e_{n-1}\in\{0,1\}$ the element $y^{e_0}x\,y^{e_1}x\cdots y^{e_{n-1}}x$ maps $0$ to $e_0+2e_1+\dots+2^{n-1}e_{n-1}$. So these $2^n$ elements are pairwise different. Their lengths are at most $2n$, and hence $\gamma(2n)\ge2^n$. The group has exponential growth. It is solvable, since the translations in $G$ form an abelian normal subgroup with an infinite cyclic quotient. So it does not contain a free subgroup of rank $2$.

:::

% history

The growth of groups was introduced by Švarc in 1955 and, independently, by Milnor in 1968, as de
Cornulier and de la Harpe report (Section 1.A of {cite}`CornulierHarpe2016`). Milnor compared the
growth of the fundamental group of a compact Riemannian manifold with the growth of volumes in the
universal covering. He showed that the fundamental group has exponential growth if all sectional
curvatures are negative. His paper contains the definition of the growth function, the comparison
of two generating sets, the convergence of $\gamma(n)^{1/n}$, the definition of exponential
growth, and the last three groups in {prf:ref}`ex-growth-of-groups` {cite:p}`Milnor1968`. The
argument for the convergence appears in a paper of Fekete of 1923, where it shows that the $n$-th
roots of the maxima of the absolute values of the Chebyshev polynomials of an infinite compact
subset of the plane converge (Satz II, p. 233 of {cite}`Fekete1923`). The book of
Ceccherini-Silberstein and D'Adderio states {prf:ref}`lem-fekete` for positive numbers (Lemma 7.13
of {cite}`CeccheriniSilbersteinDAdderio2021`). The invariance under quasi-isometries is stated in
the book of Druţu and Kapovich (Section 8.7 of {cite}`DrutuKapovich2018`).

A finitely generated group with a nilpotent subgroup of finite index has polynomial growth, and
Milnor and Wolf proved that every other finitely generated solvable group has exponential growth
(p. 54 of {cite}`Gromov1981`). The exact degree of the growth of nilpotent groups was found by
Guivarc'h, Bass, and Hartley (Section 7.10 of {cite}`CeccheriniSilbersteinDAdderio2021`). Gromov
proved in 1981 that every finitely generated group of polynomial growth has a nilpotent subgroup
of finite index {cite:p}`Gromov1981`. Milnor had asked whether there are groups of intermediate
growth, and Grigorchuk constructed such groups in 1984 {cite:p}`Grigorchuk1984`.

% formalisation-note

The bounds of {prf:ref}`thm-powers-of-finite-sets` are formalised in Mathlib in two files of the folder `Geometry/Group/Growth`. The file `LinearLowerBound.lean` by Yaël Dillies, Patrick Luo, and Eric Rodriguez contains the first two parts, and the file `QuotientInter.lean` by Yaël Dillies contains the last two. Fekete's lemma is in the file `Analysis/Subadditive.lean` by Sébastien Gouëzel. Mathlib does not define growth functions of groups, so the other results are not formalised there.
