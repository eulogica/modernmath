(sec-urysohn-tietze)=
# Urysohn's lemma and Tietze's theorem

Disjoint closed sets of a normal space are separated by continuous real functions
(Urysohn's lemma, {prf:ref}`thm-urysohn-lemma`), and continuous real functions on closed
subsets of a normal space extend to the whole space (Tietze's theorem,
{prf:ref}`thm-tietze-extension`). So normal $T_1$ spaces are Tychonoff spaces
({prf:ref}`cor-normal-completely-regular`), and the perfectly normal spaces are those
in which every closed set is the zero set of a continuous real function
({prf:ref}`thm-perfectly-normal-zero-sets`). The page ends with the shrinking lemma
for point-finite open covers ({prf:ref}`thm-shrinking-lemma`).

Normal spaces need not be $T_1$ spaces here ({prf:ref}`def-normal-space`), and
$\mathbb{R}$ and its subsets carry the usual topology. An *interval* is a nonempty
convex subset of $\mathbb{R}$, bounded or not; it may consist of one point.

:::{prf:theorem} Urysohn's lemma
:label: thm-urysohn-lemma

Let $X$ be a normal space, $A,B\subseteq X$ disjoint closed sets, and $a\leq b$ real numbers.
There is a continuous function $f\colon X\to[a,b]$ with $f(x)=a$ for every $x\in A$ and
$f(x)=b$ for every $x\in B$.
:::

:::{prf:proof}
It suffices to find $f\colon X\to[0,1]$ for $a=0$ and $b=1$, since $a+(b-a)f$ then has the
required properties. Let $Q$ be the set of the numbers $m2^{-n}$ with $n\geq0$ and
$0\leq m\leq2^n$. We choose open sets $U_r$ ($r\in Q$) such that
$$
A\subseteq U_0,\qquad U_1=X\setminus B,\qquad
\overline{U_r}\subseteq U_s\ \text{ for all } r<s \text{ in } Q .
$$
Put $U_1=X\setminus B$, and let $U_0$ be an open set with
$A\subseteq U_0\subseteq\overline{U_0}\subseteq U_1$, which exists by
{prf:ref}`prop-normal-criteria`. If $U_r$ is chosen for all $r=m2^{-n}$ with
$0\leq m\leq2^n$, choose for every odd number $k$ with $0<k<2^{n+1}$ an open set
$U_{k2^{-n-1}}$ with
$$
\overline{U_{(k-1)2^{-n-1}}}\subseteq U_{k2^{-n-1}}\subseteq\overline{U_{k2^{-n-1}}}
\subseteq U_{(k+1)2^{-n-1}},
$$
again by {prf:ref}`prop-normal-criteria`. By induction on $n$ the third condition
holds.

For $x\in X$ let $f(x)$ be the infimum of the set of the $r\in Q$ with $x\in U_r$, together
with the number $1$. Then $0\leq f\leq1$, $f=0$ on $A$, and $f=1$ on $B$, because
$U_r\subseteq U_1=X\setminus B$ for every $r$. To show that $f$ is continuous it suffices to
show that $\{f<t\}$ and $\{f>s\}$ are open for $0<t\leq1$ and $0\leq s<1$. The first set is
the union of the sets $U_r$ with $r\in Q$ and $r<t$. The second is the union of the sets
$X\setminus\overline{U_r}$ with $r\in Q$ and $r>s$: if $f(x)>s$, choose $r<r'$ in $Q$ with
$s<r<r'<f(x)$; then $x\notin U_{r'}$, so $x\notin\overline{U_r}$. Conversely, if
$x\notin\overline{U_r}$ with $r>s$, then $x\notin U_q$ for every $q\in Q$ with $q\leq r$, so
$f(x)\geq r>s$.
:::

Conversely, a space in which any two disjoint closed sets $A$ and $B$ admit a continuous
function $f\colon X\to[0,1]$ with $f=0$ on $A$ and $f=1$ on $B$ is normal, since the sets
$\{f<\frac12\}$ and $\{f>\frac12\}$ are open and disjoint.

:::{prf:corollary} Normal spaces and complete regularity
:label: cor-normal-completely-regular

Every normal $R_0$ space is completely regular. In particular every $T_4$ space is a
Tychonoff space.
:::

:::{prf:proof}
Let $X$ be a normal $R_0$ space, $F\subseteq X$ closed, and $x\in X\setminus F$. If
$y\in\overline{\{x\}}$, then $x\rightsquigarrow y$
({prf:ref}`prop-specialisation-criteria`), hence $y\rightsquigarrow x$, and
$y\notin F$, because the closed set $F$ is stable under specialisation
({prf:ref}`prop-stable-under-specialisation`). So $\overline{\{x\}}$ and $F$ are
disjoint closed sets, and {prf:ref}`thm-urysohn-lemma` gives a continuous
$f\colon X\to[0,1]$ with $f(x)=0$ and $f=1$ on $F$. A $T_4$ space is $T_0$ and $R_0$ by
{prf:ref}`thm-t1-criteria`.
:::

:::{prf:theorem} Tietze's extension theorem
:label: thm-tietze-extension

Let $X$ be a normal space, $A\subseteq X$ a closed set, and $f\colon A\to\mathbb{R}$ a
continuous function. If $J\subseteq\mathbb{R}$ is an interval with $f(A)\subseteq J$, there
is a continuous function $g\colon X\to\mathbb{R}$ with $g|_A=f$ and $g(X)\subseteq J$. In
particular $f$ has a continuous extension $X\to\mathbb{R}$, and if $f$ is bounded and $A$
is not empty, it has one with $\sup_{x\in X}|g(x)|=\sup_{x\in A}|f(x)|$.
:::

:::{prf:proof}
We first prove the theorem for $J=[-1,1]$. Suppose that $h\colon A\to[-c,c]$ is continuous,
with $c>0$. The sets $h^{-1}([-c,-c/3])$ and $h^{-1}([c/3,c])$ are disjoint and closed in
$A$, hence in $X$. By {prf:ref}`thm-urysohn-lemma` there is a continuous
$k\colon X\to[-c/3,c/3]$ that is $-c/3$ on the first set and $c/3$ on the second, and then
$|h(x)-k(x)|\leq2c/3$ for every $x\in A$. Starting with $h=f$ and $c=1$ and continuing with
the difference, we obtain continuous functions $g_1,g_2,\dots\colon X\to\mathbb{R}$ with
$$
|g_n(x)|\leq\tfrac13\bigl(\tfrac23\bigr)^{n-1}\ (x\in X),\qquad
\Bigl|f(x)-\sum_{k=1}^ng_k(x)\Bigr|\leq\bigl(\tfrac23\bigr)^n\ (x\in A).
$$
By {prf:ref}`lem-continuous-real-functions` the function $g=\sum_ng_n$ is continuous. It
satisfies $|g|\leq\sum_n\frac13(\frac23)^{n-1}=1$ and $g|_A=f$.

Now let $J$ be an arbitrary interval. If $J$ is a point, take $g$ constant. Otherwise,
composing $f$ with the homeomorphism $t\mapsto t/(1+|t|)$ of $\mathbb{R}$ onto $(-1,1)$ and
then with an affine map, we may suppose that $(-1,1)\subseteq J\subseteq[-1,1]$. By the first
part there is a continuous extension $g_0\colon X\to[-1,1]$ of $f$. The set
$B=g_0^{-1}([-1,1]\setminus J)$ is closed, because $[-1,1]\setminus J\subseteq\{-1,1\}$ is
finite, and it is disjoint from $A$. By {prf:ref}`thm-urysohn-lemma` there is a
continuous $u\colon X\to[0,1]$ with $u=0$ on $B$ and $u=1$ on $A$. The function $g=ug_0$ is
continuous and extends $f$. If $x\in B$, then $g(x)=0\in J$; if $x\notin B$, then $g(x)$
lies between the points $0$ and $g_0(x)$ of $J$. So $g(X)\subseteq J$.

If $f$ is bounded and $A\neq\emptyset$, take $J=[-c,c]$ with $c=\sup_{x\in A}|f(x)|$.
:::

:::{prf:definition} Tietze extension property
:label: def-tietze-extension-property

A topological space $Y$ has the *Tietze extension property* if for every normal space
$X$, every closed set $A\subseteq X$, and every continuous map $f\colon A\to Y$ there is a
continuous map $g\colon X\to Y$ with $g|_A=f$. Spaces with this property for the $T_4$
spaces $X$ are sometimes called absolute retracts.
:::

:::{prf:proposition} Spaces with the Tietze extension property
:label: prop-tietze-extension-property

1. The space $\mathbb{R}$ and every interval of $\mathbb{R}$, in particular $[0,\infty)$
   and every space with one point, have the Tietze extension property.
1. Products of spaces with the Tietze extension property have it. In particular $\mathbb{R}^n$ and $[0,1]^I$ have it, for
   every $n\geq0$ and every set $I$.
1. Let $Z$ be a space with the Tietze extension property and $s\colon Y\to Z$ and
   $r\colon Z\to Y$ continuous maps with $r(s(y))=y$ for every $y\in Y$. Then $Y$ has the
   Tietze extension property. In particular every space homeomorphic to $Z$ has it.
1. Let $Y$ have the Tietze extension property and let $e\colon X'\to X$ be a closed
   embedding into a normal space. For every continuous map $f\colon X'\to Y$ there is a
   continuous map $g\colon X\to Y$ with $g\circ e=f$.

:::

:::{prf:proof}
(1) A continuous map from $A$ to an interval $J$ is a continuous function
$A\to\mathbb{R}$ with values in $J$, so this is {prf:ref}`thm-tietze-extension`. A map
to a space with one point has a constant extension.

(2) A map to a product is continuous if and only if its components are
({prf:ref}`prop-product-continuity`), so one can extend the components.

(3) Let $f\colon A\to Y$ be continuous and let $g\colon X\to Z$ be a continuous extension of
$s\circ f$. Then $r\circ g$ is a continuous extension of $r\circ s\circ f=f$.

(4) The map $e$ is a homeomorphism of $X'$ onto the closed subspace $e(X')$ of $X$
({prf:ref}`prop-embeddings`), so $f\circ e^{-1}\colon e(X')\to Y$ is continuous, and
it has a continuous extension $g$ to $X$.
:::

:::{prf:theorem} Closed sets as zero sets
:label: thm-perfectly-normal-zero-sets

A topological space $X$ is perfectly normal if and only if for every closed set
$F\subseteq X$ there is a continuous function $f\colon X\to[0,1]$ with $F=f^{-1}(0)$.
:::

:::{prf:proof}
Let $X$ be perfectly normal and $F$ closed, so $F=\bigcap_{n\geq1}G_n$ with $G_n$ open. By
{prf:ref}`thm-urysohn-lemma` there are continuous functions $f_n\colon X\to[0,1]$ with
$f_n=0$ on $F$ and $f_n=1$ on $X\setminus G_n$. The function $f=\sum_{n\geq1}2^{-n}f_n$ is
continuous by {prf:ref}`lem-continuous-real-functions`, and $0\leq f\leq1$. It vanishes on
$F$, and if $x\notin F$, then $x\notin G_n$ for some $n$, and $f(x)\geq2^{-n}>0$.

Conversely, suppose that the condition holds. If $F=f^{-1}(0)$ with $f$ as in the condition,
then $F=\bigcap_{n\geq1}\{f<1/n\}$ is a $G_\delta$ set. If $A=f^{-1}(0)$ and $B=g^{-1}(0)$
are disjoint, then $f+g$ has no zeros, so $h=f/(f+g)$ is continuous by
{prf:ref}`lem-continuous-real-functions`. It is $0$ on $A$ and $1$ on $B$, so
$\{h<\frac12\}$ and $\{h>\frac12\}$ are disjoint open sets that contain $A$ and $B$. Hence
$X$ is normal.
:::

:::{prf:theorem} Shrinking lemma
:label: thm-shrinking-lemma

Let $X$ be a normal space, $F\subseteq X$ a closed set, and $(U_i)_{i\in I}$ a family of open
sets such that $F\subseteq\bigcup_{i\in I}U_i$ and every $x\in F$ belongs to $U_i$ for only
finitely many $i$. Then there are open sets $V_i$ ($i\in I$) with
$F\subseteq\bigcup_{i\in I}V_i$ and $\overline{V_i}\subseteq U_i$ for every $i$. In
particular there are closed sets $K_i\subseteq U_i$ with $F\subseteq\bigcup_{i\in I}K_i$.
:::

:::{prf:proof}
Let $P$ be the set of the pairs $(J,(V_i)_{i\in I})$ such that $J\subseteq I$, the sets
$V_i$ are open, $F\subseteq\bigcup_{i\in I}V_i$, $\overline{V_i}\subseteq U_i$ for
$i\in J$, and $V_i=U_i$ for $i\in I\setminus J$. Order $P$ by
$(J,(V_i))\leq(J',(V_i'))$ if $J\subseteq J'$ and $V_i=V_i'$ for every $i\in J$. The set $P$
contains $(\emptyset,(U_i))$.

Let $C\subseteq P$ be a nonempty chain and $J^*$ the union of the sets $J$ for
$(J,(V_i))\in C$. For $i\in J^*$ let $V_i^*$ be the set $V_i$ of any member
$(J,(V_i))$ of $C$ with $i\in J$; it does not depend on the choice. For $i\in I\setminus J^*$
let $V_i^*=U_i$. We show that $F\subseteq\bigcup_iV_i^*$. Let $x\in F$. The set $I_x$ of the
$i$ with $x\in U_i$ is finite and not empty. If some $i\in I_x$ is not in $J^*$, then
$x\in U_i=V_i^*$. Otherwise $I_x\subseteq J$ for some $(J,(V_i))\in C$, since $C$ is a chain
and $I_x$ is finite. There is $i$ with $x\in V_i\subseteq U_i$; so $i\in I_x\subseteq J$ and
$x\in V_i=V_i^*$. Hence $(J^*,(V_i^*))$ belongs to $P$ and is an upper bound of $C$.

By Zorn's lemma ({prf:ref}`thm-zorn-lemma`) there is a maximal element $(J,(V_i))$ of
$P$. Suppose that there is $j\in I\setminus J$. The closed set
$K=F\setminus\bigcup_{i\neq j}V_i$ is contained in $V_j=U_j$, so by
{prf:ref}`prop-normal-criteria` there is an open set $W$ with
$K\subseteq W\subseteq\overline{W}\subseteq U_j$. Replacing $V_j$ by $W$ gives an element of
$P$ with first component $J\cup\{j\}$ that is larger than $(J,(V_i))$, a contradiction. So
$J=I$, and the sets $V_i$ have the required properties. For the last assertion take
$K_i=\overline{V_i}$.
:::

% history

The extension theorem is older than normal spaces. Lebesgue extended continuous functions from
closed subsets of the plane in 1907, in a paper on Dirichlet's problem
{cite:p}`Lebesgue1907Dirichlet`. In 1915 Tietze proved the theorem for bounded functions on
closed subsets of arbitrary metric spaces (Theorem 3 of {cite}`Tietze1915`). Brouwer gave an
elementary proof for closed subsets of Euclidean spaces in 1918, and added in a supplement that
Tietze had been the first to state the theorem {cite:p}`Brouwer1918`. In 1919 Hausdorff derived
it, for metric spaces, from the approximation of semicontinuous functions by continuous ones
{cite:p}`Hausdorff1919`.

Urysohn's lemma appeared in 1925 in Urysohn's paper on the cardinality of connected sets
(Section 25, p. 290 of {cite}`Urysohn1925`). It served there to treat a question of Fréchet: in
which spaces are there continuous functions that are not constant? The paper deduces the
extension theorem for bounded functions on closed subsets of normal Hausdorff spaces (Section
28, p. 293 of {cite}`Urysohn1925`), and notes that the existence of the separating functions in
turn implies normality (Section 28, p. 295 of {cite}`Urysohn1925`). In the same volume Urysohn
used these functions to metrise the normal spaces with a countable base
{cite:p}`Urysohn1925Metrisation`. Tychonoff observed in 1930 that normal Hausdorff spaces are
completely regular (p. 545 of {cite}`Tychonoff1930`).

In 1936 Vedenissoff determined when the function of Urysohn's lemma can be chosen to take the
values $0$ and $1$ on the given closed sets only: this is possible for all pairs of disjoint
closed sets if and only if the space is perfectly normal (Théorème, p. 235 of
{cite}`Vedenissoff1936`). {prf:ref}`thm-perfectly-normal-zero-sets` goes back to this paper (p. 47
of {cite}`Engelking1989`). A lemma there shows that every closed set of a perfectly normal space is
the zero set of a continuous function with values in $[0,1]$ (Lemme, p. 235 of
{cite}`Vedenissoff1936`). The converse, in which only one closed set is given at a time, is stated
there for the spaces that were then called compact and bicompact (pp. 237–238 of
{cite}`Vedenissoff1936`), and for all $T_1$ spaces by Engelking (Theorem 1.5.19 of
{cite}`Engelking1989`). In Kelley's book the theorem is contained in two problems (Chapter 4,
Problems J and K of {cite}`Kelley1975`). The shrinking lemma is in Lefschetz's book of 1942
{cite:p}`Lefschetz1942`, and in the paper of Dieudonné that introduced paracompact spaces
(Théorème 6 of {cite}`Dieudonne1944`). Absolute retracts were defined by Borsuk in 1931, for
separable metrisable spaces, as the spaces that are retracts of all the spaces of this kind that
contain them {cite:p}`Borsuk1931`.

The text follows Section 15 of Willard's book {cite:p}`Willard1970`, where the converse of
Urysohn's lemma is part of the statement (Theorem 15.6 of {cite}`Willard1970`) and absolute
retracts are the spaces with the Tietze extension property for $T_4$ spaces (Problem 15D of
{cite}`Willard1970`). The proofs of Urysohn's lemma, of the extension theorem, and of the
shrinking lemma can also be found in the books of Kelley (Chapter 4, Lemma 4 of
{cite}`Kelley1975`) and Engelking (Theorems 1.5.11, 1.5.18, 1.5.19, and 2.1.8 of
{cite}`Engelking1989`).

% formalisation-note

The statements are formalised in Mathlib, in the files `Topology/UrysohnsLemma.lean`,
`Topology/UrysohnsBounded.lean`, and `Topology/TietzeExtension.lean`, by Yury
Kudryashov, `Topology/ShrinkingLemma.lean`, by Yury Kudryashov and Reid Barton,
`Topology/Separation/CompletelyRegular.lean`, by Matias Heikkilä, and
`Topology/Separation/PerfectlyNormal.lean`, by Yongxi Lin.
