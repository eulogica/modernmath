(sec-additive-energy)=
# Additive energy

The additive energy of a finite set $A$ in an abelian group is the number of solutions of the equation $a+b=a'+b'$ in $A$. Like the
size of the sumset $A+A$ it measures how much additive structure the set has. A set with small doubling has large energy, but the converse
does not hold. The energy is the sum of the squares of the numbers of representations of the elements of the group as sums of two
elements of $A$.

This page contains the following statements.

* {prf:ref}`def-representation-function`: the number of representations as a product.
* {prf:ref}`prop-representation-function`: its properties.
* {prf:ref}`def-additive-energy`: multiplicative and additive energy.
* {prf:ref}`prop-additive-energy`: simple properties.
* {prf:ref}`prop-additive-energy-upper-bound`: the upper bound, and the energy of a set and its inverse.
* {prf:ref}`thm-energy-product-set`: energy and the size of the product set.
* {prf:ref}`cor-small-doubling-large-energy`: small doubling implies large energy.
* {prf:ref}`ex-large-energy-large-doubling`: large energy without small doubling.

The groups of this page are written multiplicatively, and they need not be abelian. For an abelian group in additive notation the products
become sums. The number of elements of a finite set $A$ is denoted by $|A|$, and $A^{-1}$ is the set of the inverses of the elements of $A$.

:::{prf:definition} Number of representations
:label: def-representation-function

Let $A$ and $B$ be finite subsets of a group $G$. For $x\in G$ let $r_{A,B}(x)$ be the number of the pairs $(a,b)\in A\times B$ with
$ab=x$. The function $r_{A,B}\colon G\to\mathbb{N}$ is also called the *convolution* of $A$ and $B$.
:::

:::{prf:proposition} Number of representations
:label: prop-representation-function

Let $A$ and $B$ be finite subsets of a group $G$ and let $g,x,y\in G$.

1. We have $r_{A,B}(x)>0$ if and only if $x\in AB$. Moreover, $r_{A,B}(x)\leq|A|$ and $r_{A,B}(x)\leq|B|$.
1. We have $|xA\cap yB|=r_{A,B^{-1}}(x^{-1}y)$. In particular, $|A\cap xB|=r_{A,B^{-1}}(x)$.
1. We have $r_{A,B}(x^{-1})=r_{B^{-1},A^{-1}}(x)$.
1. We have $r_{Ag,B}(x)=r_{A,gB}(x)$, $r_{gA,B}(x)=r_{A,B}(g^{-1}x)$, and $r_{A,Bg}(x)=r_{A,B}(xg^{-1})$.
1. If $G$ is finite, then $r_{G,B}(x)=|B|$ and $r_{A,G}(x)=|A|$.
:::

:::{prf:proof}
(1) The first assertion holds by definition. If $ab=x$, then $a$ determines $b=a^{-1}x$, and $b$ determines $a=xb^{-1}$.

(2) If $z\in xA\cap yB$, then $a=x^{-1}z\in A$ and $b=y^{-1}z\in B$, and $ab^{-1}=x^{-1}y$. Conversely, if $a\in A$ and $b\in B$ satisfy
$ab^{-1}=x^{-1}y$, then $xa=yb$ is an element of $xA\cap yB$. These two maps are inverse to each other. The second assertion is the case
where the first element is $1$.

(3) We have $ab=x^{-1}$ if and only if $b^{-1}a^{-1}=x$.

(4) The pairs $(ag,b)$ with $agb=x$ correspond to the pairs $(a,gb)$ with $agb=x$. The equation $gab=x$ is equivalent to $ab=g^{-1}x$, and
$abg=x$ is equivalent to $ab=xg^{-1}$.

(5) For every $b\in B$ there is exactly one $a\in G$ with $ab=x$, and for every $a\in A$ there is exactly one $b\in G$ with $ab=x$.
:::

:::{prf:definition} Additive energy
:label: def-additive-energy

Let $A$ and $B$ be finite subsets of a group. The *multiplicative energy* $E(A,B)$ of $A$ and $B$ is the number of the quadruples
$(a,a',b,b')\in A\times A\times B\times B$ with $ab=a'b'$. If the group is abelian and written additively, the condition is $a+b=a'+b'$,
and $E(A,B)$ is called the *additive energy*. The energy of $A$ is $E(A)=E(A,A)$.
:::

:::{prf:proposition} Additive energy
:label: prop-additive-energy

Let $A$ and $B$ be finite subsets of a group $G$.

1. We have $E(A,B)=\sum_{x\in AB}r_{A,B}(x)^2$.
1. If $A\subseteq A'$ and $B\subseteq B'$ for finite subsets $A'$ and $B'$ of $G$, then $E(A,B)\leq E(A',B')$.
1. We have $|A|\,|B|\leq E(A,B)$. So $E(A,B)=0$ if and only if $A=\emptyset$ or $B=\emptyset$.
1. If $G$ is abelian, then $E(A,B)=E(B,A)$.
1. If $G$ is finite and abelian, then $E(G,B)=|G|\,|B|^2$ and $E(A,G)=|G|\,|A|^2$.
:::

:::{prf:proof}
(1) We sort the quadruples by the value $x=ab=a'b'$. For a given $x$ there are $r_{A,B}(x)$ choices for $(a,b)$ and as many
for $(a',b')$.

(2) Every quadruple for $A$ and $B$ is a quadruple for $A'$ and $B'$.

(3) The quadruples $(a,a,b,b)$ with $a\in A$ and $b\in B$ satisfy the condition. If $A$ or $B$ is empty, there are no quadruples.

(4) If $G$ is abelian, then $ab=a'b'$ is equivalent to $ba=b'a'$.

(5) By (1) and {prf:ref}`prop-representation-function` (5), $E(G,B)$ is the sum of $|B|^2$ over all $x\in GB$. If $B$ is not empty,
then $GB=G$, and if $B$ is empty, both sides are $0$. The second equation follows with (4).
:::

:::{prf:proposition} Upper bound for the energy
:label: prop-additive-energy-upper-bound

Let $A$ and $B$ be finite subsets of a group.

1. We have $E(A,B)\leq|A|\,|B|\min\{|A|,|B|\}\leq|A|^{3/2}|B|^{3/2}$. In particular, $E(A)\leq|A|^3$.
1. We have $E(A,A^{-1})=E(A^{-1},A)$.
:::

:::{prf:proof}
(1) Let $m=\min\{|A|,|B|\}$. By {prf:ref}`prop-representation-function` (1) we have $r_{A,B}(x)\leq m$ for all $x$. The sum
of the numbers $r_{A,B}(x)$ is $|A|\,|B|$, because every pair $(a,b)$ is counted for exactly one $x$. So
{prf:ref}`prop-additive-energy` (1) gives $E(A,B)\leq m\,|A|\,|B|$. Finally, $m\leq|A|^{1/2}|B|^{1/2}$.

(2) Let $a,a',c,c'\in A$. The equation $ac^{-1}=a'c'^{-1}$ holds if and only if $a'^{-1}a=c'^{-1}c$. So
$(a,a',c^{-1},c'^{-1})$ is one of the quadruples for $E(A,A^{-1})$ if and only if $(a'^{-1},c'^{-1},a,c)$ is one of the quadruples for
$E(A^{-1},A)$.
:::

:::{prf:theorem} Energy and the size of the product set
:label: thm-energy-product-set

Let $A$, $B$, and $C$ be finite subsets of a group.

1. If $m$ is the number of the pairs $(a,b)\in A\times B$ with $ab\in C$, then $m^2\leq|C|\,E(A,B)$.
1. We have $|A|^2|B|^2\leq|AB|\,E(A,B)$.
:::

:::{prf:proof}
(1) We have $m=\sum_{x\in C}r_{A,B}(x)$. The Cauchy–Schwarz inequality gives

$$
m^2\leq|C|\sum_{x\in C}r_{A,B}(x)^2\leq|C|\sum_{x\in AB}r_{A,B}(x)^2=|C|\,E(A,B).
$$

Here we have used that $r_{A,B}(x)=0$ for $x\notin AB$ and {prf:ref}`prop-additive-energy` (1).

(2) For $C=AB$ we have $m=|A|\,|B|$.
:::

:::{prf:corollary} Small doubling implies large energy
:label: cor-small-doubling-large-energy

Let $A$ be a finite subset of a group with $|AA|\leq K|A|$ for a real number $K>0$. Then $E(A)\geq|A|^3/K$.
:::

:::{prf:proof}
We may assume that $A$ is not empty. {prf:ref}`thm-energy-product-set` (2) gives $|A|^4\leq|AA|\,E(A)\leq K|A|\,E(A)$.
:::

:::{prf:example} Large energy without small doubling
:label: ex-large-energy-large-doubling

Let $n\geq1$ be an integer, let $P=\{1,2,\dots,n\}$ and $Q=\{2n,4n,8n,\dots,2^nn\}$, and let $A=P\cup Q$. Then $|A|=2n$,
$E(A)\geq|A|^3/16$, and $|A+A|\geq|A|^2/4$.
:::

:::{prf:proof}
The elements of $Q$ are greater than $n$, so $|A|=2n$. We have $|P+P|=2n-1\leq2|P|$. By
{prf:ref}`cor-small-doubling-large-energy` and {prf:ref}`prop-additive-energy` (2) we have $E(A)\geq E(P)\geq n^3/2=|A|^3/16$.
For $k\in\{1,\dots,n\}$ the $n$ sums $2^kn+j$ with $j\in P$ belong to $A+A$ and lie in the interval from $2^kn+1$ to $(2^k+1)n$.
These intervals
are pairwise disjoint, because $(2^k+1)n\leq2^{k+1}n$. So $|A+A|\geq n^2=|A|^2/4$.
:::

% history

Tao writes that in the notation of Gowers the energy counts the multiplicative quadruples of the two sets, and that in the
commutative case the
energy has a useful representation by the Fourier transform (Remark 4.2 of {cite}`Tao2008`). He calls
{prf:ref}`prop-additive-energy-upper-bound` (2) a weak form of commutativity. It is striking because the sizes of the
sets $AA^{-1}$ and $A^{-1}A$ can be very different (Remark 4.4 of {cite}`Tao2008`).

{prf:ref}`ex-large-energy-large-doubling` shows that there is no converse of {prf:ref}`cor-small-doubling-large-energy`.
Balog and Szemerédi proved in 1994 that every set of large energy contains a large subset of small doubling. Their proof used the
regularity method. Gowers gave a new proof with much better bounds in 2001, which was important for his proof of Szemerédi's theorem on
arithmetic progressions (Section 7.13 of {cite}`Zhao2023`).

% formalisation-note

The results of this page are formalised in Mathlib by Yaël Dillies and Ella Yu, in the file
`Mathlib/Combinatorics/Additive/Energy.lean`, and by Yaël Dillies, Strahinja Gvozdić, and Bhavik Mehta, in the file
`Mathlib/Combinatorics/Additive/Convolution.lean`. {prf:ref}`prop-additive-energy-upper-bound` and
{prf:ref}`ex-large-energy-large-doubling` are not in these files.
