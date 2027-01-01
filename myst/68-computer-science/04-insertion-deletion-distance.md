(sec-insertion-deletion-distance-of-words)=
# Insertion-deletion distance of words

The insertion-deletion distance of two words is the least number of steps, each of which deletes or inserts one letter, that lead from the
first word to the second one. It is also the number of the letters that are left over when a longest common subsequence is removed from both
words. For example, the words *kitten* and *sitting* have the longest common subsequence *ittn*. It is left when the letters k and e of the
first word are deleted, and the second word arises from it by the insertion of s, i, and g. So the distance is $5$. Divided by the sum of
the lengths of the two words, the distance becomes a number between $0$ and $1$, here $5/13$, which measures how badly the two words can be
matched when the order of the letters is respected.

This page contains, as its main results, the theorem that the insertion-deletion distance is a metric, with its description by deletions and
insertions and the comparison with the Hamming distance ({prf:ref}`prop-insertion-deletion-distance-is-a-metric`); the behaviour of the
distance under concatenation, and the cutting of two words into cells whose distances add up to the distance of the words
({prf:ref}`prop-ordered-matchings-of-words`); a lower bound for the normalised distance of two words that arise from two other words when
their letters are replaced by blocks of one length ({prf:ref}`lem-distance-of-expanded-words`); and the theorem that the normalised distance
does not change if every letter is repeated the same number of times ({prf:ref}`prop-distance-of-repeated-letters`).

It also contains the definition of ordered matchings, of the distance, and of the normalised distance
({prf:ref}`def-insertion-deletion-distance`); the recursion for the length of a longest common subsequence
({prf:ref}`prop-recursion-for-longest-common-subsequences`); examples ({prf:ref}`ex-distances-of-short-words`); the definition of cuttings
along two factorisations ({prf:ref}`def-cutting-along-factorisations`); the change of the distance when some letters are deleted
({prf:ref}`lem-distance-after-deleting-letters`); and a lemma on weights that produces ordered matchings
({prf:ref}`lem-weights-on-a-staircase`).

In ergodic theory the normalised distance is applied to words that describe long pieces of the orbits of two maps, in particular in the
study of Kakutani equivalence (see {prf:ref}`def-kakutani-equivalence`).

**Conventions.** Words over a set $A$, their length $|u|$, the empty word $\varepsilon$, the concatenation $uv$, the reversal $u^R$, and the
set $A^*$ of all words over $A$ are those of {prf:ref}`def-formal-language`. The set $A$ can be infinite. For $n\geq0$ the word $u^n$ is the
concatenation of $n$ copies of $u$. A concatenation of no words is $\varepsilon$, and a sum without summands is $0$.

(sec-longest-common-subsequences)=
## Longest common subsequences and the distance

:::{prf:definition} Insertion-deletion distance
:label: def-insertion-deletion-distance

Let $A$ be a set, and let $u=u_1\cdots u_p$ and $v=v_1\cdots v_q$ be words over $A$ with the letters $u_i$ and $v_j$.

1. A *factor* of $u$ is a word $u_{i+1}u_{i+2}\cdots u_j$ with $0\leq i\leq j\leq p$, and a *subsequence* of $u$ is a word
   $u_{i_1}u_{i_2}\cdots u_{i_t}$ with $t\geq0$ and $1\leq i_1<i_2<\dots<i_t\leq p$.
1. An *ordered matching* between $u$ and $v$ is a set $M\subseteq\{1,\dots,p\}\times\{1,\dots,q\}$ such that $u_i=v_j$ for every $(i,j)\in
   M$, and such that for any two different elements $(i,j)$ and $(i',j')$ of $M$ either $i<i'$ and $j<j'$, or $i'<i$ and $j'<j$.
1. The largest number of elements of an ordered matching between $u$ and $v$ is denoted by $m(u,v)$. The *insertion-deletion distance* of
   $u$ and $v$ is

   $$
     \Delta(u,v)=|u|+|v|-2m(u,v).
   $$
1. The *normalised insertion-deletion distance* of $u$ and $v$ is

   $$
     \bar f(u,v)=\frac{\Delta(u,v)}{|u|+|v|}=1-\frac{2m(u,v)}{|u|+|v|}
   $$

   if $u$ and $v$ are not both empty, and $\bar f(\varepsilon,\varepsilon)=0$.
:::

The elements of an ordered matching with $t$ elements can be written as $(i_1,j_1),\dots,(i_t,j_t)$ with $i_1<\dots<i_t$ and
$j_1<\dots<j_t$, and then $u_{i_1}\cdots u_{i_t}=v_{j_1}\cdots v_{j_t}$ is a subsequence of both words. Every word that is a subsequence of
$u$ and of $v$ arises in this way. So $m(u,v)$ is the length of a *longest common subsequence* of $u$ and $v$, and $\Delta(u,v)$ is the
number of the letters of $u$ and $v$ that remain unmatched. A factor consists of consecutive letters, while there can be other letters
between those of a subsequence. In ergodic theory the normalised distance is called the $\bar f$-*distance*.

Often the substitution of one letter for another is admitted as a single step beside deletions and insertions. The least number
$\Delta'(u,v)$ of such steps that lead from $u$ to $v$ is the *Levenshtein distance*. A substitution can be replaced by a deletion and an
insertion, and so $\Delta'(u,v)\leq\Delta(u,v)\leq2\Delta'(u,v)$ by {prf:ref}`prop-insertion-deletion-distance-is-a-metric`(2) below. The
name *edit distance* is in use for both numbers. On this page there are no substitutions: the exchange of one letter costs two steps.

:::{prf:proposition} Recursion for the longest common subsequence
:label: prop-recursion-for-longest-common-subsequences

Let $A$ be a set, let $u$ and $v$ be words over $A$, and let $a,b\in A$. Then $m(u,\varepsilon)=m(\varepsilon,v)=0$, and

$$
m(ua,vb)=
\begin{cases}
m(u,v)+1&\text{if }a=b,\\
\max\{m(ua,v),\,m(u,vb)\}&\text{if }a\neq b.
\end{cases}
$$
:::

:::{prf:proof}
The only ordered matching between two words of which one is empty is the empty set. Let $p=|u|$ and $q=|v|$. An ordered matching between
$ua$ and $v$, or between $u$ and $vb$, is also one between $ua$ and $vb$. If $a=b$, then an ordered matching between $u$ and $v$ together
with the pair $(p+1,q+1)$ is one between $ua$ and $vb$. This proves the inequality $\geq$ in both cases.

Let $M$ be an ordered matching between $ua$ and $vb$ with $m(ua,vb)$ elements. Two different elements of $M$ differ in both coordinates. So
$M$ has at most one element of the form $(p+1,j)$ and at most one of the form $(i,q+1)$. If it has both, then they are equal: otherwise one
of them is smaller than the other in both coordinates, but $p+1\geq i$ and $q+1\geq j$. In this case the element is $(p+1,q+1)$, and $a=b$.

Let $a=b$. Then $M$ has at most one element with a coordinate $p+1$ in the first place or $q+1$ in the second place, and the other elements
form an ordered matching between $u$ and $v$. So $m(ua,vb)\leq m(u,v)+1$. Let $a\neq b$. Then $M$ has no element of the form $(p+1,j)$, or
it has no element of the form $(i,q+1)$. In the first case $M$ is an ordered matching between $u$ and $vb$, and in the second case one
between $ua$ and $v$. This proves the inequality $\leq$.
:::

So the numbers $m(u_1\cdots u_i,v_1\cdots v_j)$ with $0\leq i\leq p$ and $0\leq j\leq q$ can be computed one after the other, and the last
one is $m(u,v)$.

:::{prf:proposition} The insertion-deletion distance is a metric
:label: prop-insertion-deletion-distance-is-a-metric

Let $A$ be a set.

1. The insertion-deletion distance $\Delta$ is a metric on $A^*$. For all words $u$ and $v$ over $A$

   $$
     \big||u|-|v|\big|\leq\Delta(u,v)\leq|u|+|v|,
   $$

   and $\Delta(u,v)=|u|+|v|$ if and only if $u$ and $v$ have no letter in common.
1. For words $u$ and $v$ over $A$, the number $\Delta(u,v)$ is the least $n\geq0$ for which there are words $w_0,\dots,w_n$ over $A$ with
   $w_0=u$ and $w_n=v$ such that each word $w_i$ with $1\leq i\leq n$ arises from $w_{i-1}$ by the deletion of one letter or by the
   insertion of one letter at some place.
1. Let $u$ and $v$ be words over $A$ that are not both empty. Then

   $$
     0\leq\frac{\big||u|-|v|\big|}{|u|+|v|}\leq\bar f(u,v)\leq1.
   $$

   Moreover, $\bar f(u,v)=0$ if and only if $u=v$, and $\bar f(u,v)=1$ if and only if $u$ and $v$ have no letter in common.
1. Let $n\geq1$, and let $u$ and $v$ be words of length $n$ over $A$. Let $d(u,v)$ be the Hamming distance of $u$ and $v$, that is, the
   number of the indices $i$ with $u_i\neq v_i$. Then

   $$
     \bar f(u,v)=1-\frac{m(u,v)}{n}=\frac{\Delta(u,v)}{2n}\leq\frac{d(u,v)}{n}.
   $$

   The function $\bar f$ is a metric on the set of the words of length $n$ over $A$.
:::

:::{prf:proof}
(1) Two different elements of an ordered matching differ in both coordinates. So $0\leq m(u,v)\leq\min(|u|,|v|)$, and this gives the two
inequalities. If $u_i=v_j$, then $\{(i,j)\}$ is an ordered matching. So $m(u,v)=0$ if and only if $u$ and $v$ have no letter in common.

We have $\Delta(u,v)\geq0$. The exchange of the coordinates shows that $m(u,v)=m(v,u)$, and so $\Delta(u,v)=\Delta(v,u)$. The pairs $(i,i)$
with $1\leq i\leq|u|$ form an ordered matching between $u$ and $u$, and so $\Delta(u,u)=0$. Conversely, let $\Delta(u,v)=0$. Then $|u|=|v|$
by the first inequality, and $m(u,v)=|u|$. An ordered matching with $|u|$ elements, written in increasing order, consists of the pairs
$(1,1),(2,2),\dots,(|u|,|u|)$. So $u=v$.

For the triangle inequality let $u$, $v$, and $w$ be words over $A$, and let $M$ be an ordered matching between $u$ and $v$ with $m(u,v)$
elements and $N$ one between $v$ and $w$ with $m(v,w)$ elements. Let $P$ be the set of the pairs $(i,k)$ for which there is an index $j$
with $(i,j)\in M$ and $(j,k)\in N$. If $(i,k)\in P$ belongs to $j$, then $u_i=v_j=w_k$. Let $(i,k)$ and $(i',k')$ be different elements of
$P$ that belong to $j$ and $j'$. If $j=j'$, then $i=i'$ and $k=k'$, because different elements of $M$, and of $N$, differ in both
coordinates. So $j\neq j'$, and we may assume that $j<j'$. Then $i<i'$ and $k<k'$. Hence $P$ is an ordered matching between $u$ and $w$. Its
elements correspond bijectively to the indices $j$ that are the second coordinate of an element of $M$ and the first coordinate of an
element of $N$. The word $v$ has $|v|$ indices, of which $m(u,v)$ have the first property and $m(v,w)$ have the second one. So at least
$m(u,v)+m(v,w)-|v|$ indices have both. So $m(u,w)\geq m(u,v)+m(v,w)-|v|$, and

$$
\Delta(u,w)\leq|u|+|w|+2|v|-2m(u,v)-2m(v,w)=\Delta(u,v)+\Delta(v,w).
$$

(2) Let $w'$ arise from a word $w$ by the deletion of one letter. The remaining $|w|-1$ letters give an ordered matching between $w$ and
$w'$, and so $\Delta(w,w')\leq2|w|-1-2(|w|-1)=1$. Since $\Delta$ is symmetric, $\Delta(w,w')\leq1$ also holds if $w'$ arises from $w$ by the
insertion of one letter. So $\Delta(u,v)\leq n$ for every sequence $w_0,\dots,w_n$ as in (2), by the triangle inequality.

Conversely, let $M$ be an ordered matching between $u$ and $v$ with $m(u,v)$ elements. We delete from $u$, one after the other, the
$|u|-m(u,v)$ letters whose index is not the first coordinate of an element of $M$. The remaining word consists of the letters of $v$ whose
index is the second coordinate of an element of $M$, in their order. The insertion of the other $|v|-m(u,v)$ letters of $v$ gives $v$. These
are $\Delta(u,v)$ steps.

(3) This follows from (1) by division by $|u|+|v|$.

(4) The two equalities hold by {prf:ref}`def-insertion-deletion-distance`, since $|u|+|v|=2n$. The pairs $(i,i)$ with $u_i=v_i$ form an
ordered matching with $n-d(u,v)$ elements. So $m(u,v)\geq n-d(u,v)$, which is the inequality. On the words of length $n$ the function $\bar
f$ is the metric $\Delta$, multiplied by the number $1/(2n)$.
:::

:::{prf:example} Distances of some words
:label: ex-distances-of-short-words

Let $a$ and $b$ be different letters.

1. For $p,q\geq0$, not both $0$, we have $m(a^p,a^q)=\min(p,q)$ and $\bar f(a^p,a^q)=|p-q|/(p+q)$.
1. Let $n\geq1$. The words $(ab)^n=a(ba)^{n-1}b$ and $(ba)^n=(ba)^{n-1}ba$ differ at every place, so their Hamming distance is $2n$. They
   have the common subsequence $(ba)^{n-1}b$ of length $2n-1$, and they are different. So $m((ab)^n,(ba)^n)=2n-1$,
   $\Delta((ab)^n,(ba)^n)=2$, and $\bar f((ab)^n,(ba)^n)=1/(2n)$.
1. Let $n\geq1$. An ordered matching between $a^nb^n$ and $b^na^n$ cannot contain a pair of letters $a$ and a pair of letters $b$, because
   the first pair would come before the second one in one word and after it in the other word. So $m(a^nb^n,b^na^n)=n$ and $\bar
   f(a^nb^n,b^na^n)=1/2$.
1. Let $u=abababab$, $v=aabbaabb$, and $w=aaaabbbb$. The recursion of {prf:ref}`prop-recursion-for-longest-common-subsequences` gives
   $m(u,v)=6$, $m(v,w)=6$, and $m(u,w)=5$. Longest common subsequences are $aabbab$, $aabbbb$, and $aaaab$. So $\bar f(u,v)=\bar f(v,w)=1/4$
   and $\bar f(u,w)=3/8$. The three words contain each of the two letters four times, but in runs of different lengths.
1. The function $\bar f$ is not a metric on the set of all words. For the words $a$, $ab$, and $b$ the triangle inequality fails, since
   $\bar f(a,ab)=\bar f(ab,b)=1/3$ and $\bar f(a,b)=1$.
:::

(sec-concatenations-and-cuttings-of-words)=
## Concatenations and cuttings

When two words are concatenations of shorter ones, an ordered matching between them can be followed from left to right, and both words can
be cut each time when it reaches the end of one of the shorter words, in the first word or in the second one. The following definition
describes the result.

:::{prf:definition} Cutting along two factorisations
:label: def-cutting-along-factorisations

Let $a,b\geq1$.

1. A *staircase* from $(1,1)$ to $(a,b)$ is a sequence $(k_1,l_1),\dots,(k_r,l_r)$ of pairs of integers with $(k_1,l_1)=(1,1)$ and
   $(k_r,l_r)=(a,b)$ such that $(k_{s+1},l_{s+1})$ is $(k_s+1,l_s)$ or $(k_s,l_s+1)$ for $1\leq s<r$. Then $r=a+b-1$.
1. Let $U_1,\dots,U_a$ and $V_1,\dots,V_b$ be words over a set $A$, some of which can be empty. A *cutting* of the concatenations $U_1\cdots
   U_a$ and $V_1\cdots V_b$ consists of a staircase $(k_1,l_1),\dots,(k_r,l_r)$ from $(1,1)$ to $(a,b)$ and of words $x_1,\dots,x_r$ and
   $y_1,\dots,y_r$ over $A$ with the following property. For $1\leq k\leq a$ the word $U_k$ is the concatenation of the words $x_s$ with
   $k_s=k$, and for $1\leq l\leq b$ the word $V_l$ is the concatenation of the words $y_s$ with $l_s=l$, in both cases in the order of the
   indices $s$. The pairs $(x_s,y_s)$ with $1\leq s\leq r$ are the *cells* of the cutting.
:::

The numbers $k_s$ and $l_s$ do not decrease when $s$ grows. So in (2) $x_1\cdots x_r=U_1\cdots U_a$ and $y_1\cdots y_r=V_1\cdots V_b$. The
word $x_s$ is a factor of $U_{k_s}$, and $y_s$ is a factor of $V_{l_s}$. For instance, let $a=b=2$. Then there are three cells, and in the
staircase $(1,1),(2,1),(2,2)$ the word $x_1$ is $U_1$, and $y_3$ is $V_2$, while $U_2=x_2x_3$ and $V_1=y_1y_2$.

:::{prf:proposition} Ordered matchings of words
:label: prop-ordered-matchings-of-words

Let $A$ be a set.

1. If $u'$ is a subsequence of a word $u$ over $A$, and $v'$ is a subsequence of a word $v$ over $A$, then $m(u',v')\leq m(u,v)$.
1. Let $u$ and $v$ be words over $A$. Then $m(u^R,v^R)=m(u,v)$. Let $g\colon A\to B$ be a map, and let $g(w)=g(w_1)\cdots g(w_n)$ for a word
   $w=w_1\cdots w_n$ over $A$. Then $m(g(u),g(v))\geq m(u,v)$, with equality if $g$ is injective. So

   $$
     \Delta(u^R,v^R)=\Delta(u,v),\qquad\Delta(g(u),g(v))\leq\Delta(u,v),
   $$

   and both assertions hold for $\bar f$ in the place of $\Delta$.
1. For $n\geq1$ and words $x_1,\dots,x_n$ and $y_1,\dots,y_n$ over $A$

   $$
     \begin{aligned}
     m(x_1\cdots x_n,\,y_1\cdots y_n)&\geq m(x_1,y_1)+\dots+m(x_n,y_n),\\
     \Delta(x_1\cdots x_n,\,y_1\cdots y_n)&\leq\Delta(x_1,y_1)+\dots+\Delta(x_n,y_n).
     \end{aligned}
   $$
1. Let $a,b\geq1$, and let $u=U_1\cdots U_a$ and $v=V_1\cdots V_b$ be concatenations of words over $A$. There is a cutting of $U_1\cdots
   U_a$ and $V_1\cdots V_b$ whose cells $(x_1,y_1),\dots,(x_r,y_r)$ satisfy

   $$
     m(u,v)=\sum_{s=1}^rm(x_s,y_s),\qquad\Delta(u,v)=\sum_{s=1}^r\Delta(x_s,y_s).
   $$
1. In the situation of (4), let $L>0$ be a real number with $|U_k|\geq L$ for $1<k<a$ and $|V_l|\geq L$ for $1<l<b$. Then the number
   $r=a+b-1$ of the cells is at most $(|u|+|v|)/L+3$.
:::

:::{prf:proof}
(1) Let $u'=u_{i_1}\cdots u_{i_t}$ with $i_1<\dots<i_t$ and $v'=v_{j_1}\cdots v_{j_{t'}}$ with $j_1<\dots<j_{t'}$. The map
$(e,e')\mapsto(i_e,j_{e'})$ is injective and takes every ordered matching between $u'$ and $v'$ to one between $u$ and $v$.

(2) Let $p=|u|$ and $q=|v|$. The map $(i,j)\mapsto(p+1-i,q+1-j)$ takes the ordered matchings between $u$ and $v$ bijectively to those
between $u^R$ and $v^R$. An ordered matching between $u$ and $v$ is also one between $g(u)$ and $g(v)$, since $u_i=v_j$ implies
$g(u_i)=g(v_j)$, and the converse holds if $g$ is injective. The words $u$, $u^R$, and $g(u)$ have the same length. So the assertions on
$\Delta$ and $\bar f$ follow.

(3) Let $M_s$ be an ordered matching between $x_s$ and $y_s$ with $m(x_s,y_s)$ elements. We add $|x_1|+\dots+|x_{s-1}|$ to the first and
$|y_1|+\dots+|y_{s-1}|$ to the second coordinates of the elements of $M_s$. The union of the sets obtained in this way for $s=1,\dots,n$ is
an ordered matching between $x_1\cdots x_n$ and $y_1\cdots y_n$. This proves the first inequality, and the second one follows from it.

(4) Let $p=|u|$ and $q=|v|$, and let $M$ be an ordered matching between $u$ and $v$ with $m(u,v)$ elements, which are
$(i_1,j_1),\dots,(i_t,j_t)$ with $i_1<\dots<i_t$ and $j_1<\dots<j_t$. Let $(i_0,j_0)=(0,0)$. We first construct a sequence of points of
$\{0,\dots,p\}\times\{0,\dots,q\}$ that begins with $(0,0)$ and ends with $(p,q)$ and in which every point arises from the one before it by
the addition of $(1,0)$, $(0,1)$, or $(1,1)$. We call it the path. For $0\leq e<t$ it goes from $(i_e,j_e)$ first with steps $(1,0)$ and
then with steps $(0,1)$ to $(i_{e+1}-1,j_{e+1}-1)$, and then with one step $(1,1)$ to $(i_{e+1},j_{e+1})$. This is possible since $i_e\leq
i_{e+1}-1$ and $j_e\leq j_{e+1}-1$. From $(i_t,j_t)$ it goes with steps $(1,0)$ and $(0,1)$ to $(p,q)$. Along the path no coordinate
decreases, and every coordinate grows by at most $1$ in every step. So the first coordinates of the points of the path take all values
$0,\dots,p$, and the second ones all values $0,\dots,q$.

For $1\leq k<a$ let $P_k$ be the first point of the path whose first coordinate is $|U_1\cdots U_k|$, and for $1\leq l<b$ let $Q_l$ be the
first point of the path whose second coordinate is $|V_1\cdots V_l|$. Along the path, $P_{k+1}$ does not come before $P_k$, and $Q_{l+1}$
does not come before $Q_l$. We put $r=a+b-1$. The $a-1$ points $P_k$ and the $b-1$ points $Q_l$, each listed separately even if some of them
coincide, can be arranged in one sequence $z_1,\dots,z_{r-1}$ in which no point comes earlier on the path than its predecessor in the
sequence, and in which the points $P_k$ stand in the order of $k$ and the points $Q_l$ in the order of $l$. Let $z_0=(0,0)$ and $z_r=(p,q)$.
For $1\leq s\leq r$ let $k_s-1$ be the number of the points $P_k$, and $l_s-1$ the number of the points $Q_l$, among $z_1,\dots,z_{s-1}$.
Then $(k_1,l_1),\dots,(k_r,l_r)$ is a staircase from $(1,1)$ to $(a,b)$. Let $z_s=(p_s,q_s)$ for $0\leq s\leq r$, let $x_s$ be the word of
the letters $u_i$ with $p_{s-1}<i\leq p_s$, and let $y_s$ be the word of the letters $v_j$ with $q_{s-1}<j\leq q_s$.

We show that this is a cutting. Let $1\leq k\leq a$. We have $k_s=k$ if and only if $P_1,\dots,P_{k-1}$ are among $z_1,\dots,z_{s-1}$ and
$P_k,\dots,P_{a-1}$ are not. So the indices $s$ with $k_s=k$ are those with $s'<s\leq s''$, where $s'$ is the number of the place at which
$P_{k-1}$ stands in the sequence, or $s'=0$ if $k=1$, and $s''$ is that of $P_k$, or $s''=r$ if $k=a$. The concatenation of the words $x_s$
for these indices $s$ consists of the letters $u_i$ with $p_{s'}<i\leq p_{s''}$, and $p_{s'}=|U_1\cdots U_{k-1}|$ and $p_{s''}=|U_1\cdots
U_k|$. This word is $U_k$. The same argument applies to the words $y_s$ and $V_l$.

Let $(i,j)\in M$. The points $(i-1,j-1)$ and $(i,j)$ are neighbours on the path. So each of the points $z_0,\dots,z_r$ is either $(i-1,j-1)$
or before it, or it is $(i,j)$ or after it. The first alternative holds for $z_0$ and the second one for $z_r$. Let $s$ be the least index
for which the second one holds. Then $p_{s-1}\leq i-1<i\leq p_s$ and $q_{s-1}\leq j-1<j\leq q_s$, and so $u_i$ is a letter of $x_s$ and
$v_j$ is one of $y_s$ in the construction above. Hence $M$ is the disjoint union of sets $M_1,\dots,M_r$ such that $M_s$ becomes an ordered
matching between $x_s$ and $y_s$ when $p_{s-1}$ is subtracted from the first and $q_{s-1}$ from the second coordinates. With (3) we obtain

$$
m(u,v)=\sum_{s=1}^r|M_s|\leq\sum_{s=1}^rm(x_s,y_s)\leq m(u,v).
$$

So there is equality, and the formula for $\Delta$ follows, since the lengths of the words $x_s$ add up to $|u|$ and those of the words
$y_s$ to $|v|$.

(5) If $a\geq2$, then at least $a-2$ of the words $U_k$ have a length of at least $L$, and so $(a-2)L\leq|u|$. This also holds if $a=1$. In
the same way $(b-2)L\leq|v|$. The sum of the two inequalities gives $a+b-1\leq(|u|+|v|)/L+3$.
:::

By (3) the sum of the distances of the cells is at least $\Delta(u,v)$ for every cutting of $U_1\cdots U_a$ and $V_1\cdots V_b$, and (4)
says that it is equal to $\Delta(u,v)$ for at least one of them.

:::{prf:lemma} Deletion of letters
:label: lem-distance-after-deleting-letters

Let $u$ and $v$ be words over a set $A$, let $u'$ be a subsequence of $u$ and $v'$ a subsequence of $v$, and let $r=(|u|-|u'|)+(|v|-|v'|)$
be the number of the letters that are deleted in the passage from $u$ and $v$ to $u'$ and $v'$.

1. $|\Delta(u,v)-\Delta(u',v')|\leq r$.
1. If $u$ and $v$ are not both empty, then

   $$
     \bar f(u',v')-\frac{2r}{|u|+|v|}\leq\bar f(u,v)\leq\bar f(u',v')+\frac{r}{|u|+|v|}.
   $$
1. If $u'$ and $v'$ are not both empty, then

   $$
     \bar f(u',v')\geq\bar f(u,v)-\frac{r}{|u'|+|v'|}.
   $$
:::

:::{prf:proof}
(1) Since $u'$ is a subsequence of $u$ and of $u'$, we have $m(u,u')\geq|u'|$, and so $\Delta(u,u')\leq|u|-|u'|$. In the same way
$\Delta(v,v')\leq|v|-|v'|$. By the triangle inequality ({prf:ref}`prop-insertion-deletion-distance-is-a-metric`(1)) the numbers
$\Delta(u,v)$ and $\Delta(u',v')$ differ by at most $\Delta(u,u')+\Delta(v,v')\leq r$.

(2) Let $Z=|u|+|v|$. Then $|u'|+|v'|=Z-r$, and $\Delta(u',v')=(Z-r)\bar f(u',v')$, also if $u'$ and $v'$ are both empty. By (1) and since
$\bar f(u',v')\leq1$,

$$
Z\bar f(u,v)=\Delta(u,v)\geq(Z-r)\bar f(u',v')-r\geq Z\bar f(u',v')-2r,
$$

and $Z\bar f(u,v)\leq(Z-r)\bar f(u',v')+r\leq Z\bar f(u',v')+r$. Division by $Z$ gives the two inequalities.

(3) Let $Z'=|u'|+|v'|$. By (1)

$$
Z'\bar f(u',v')=\Delta(u',v')\geq\Delta(u,v)-r=(Z'+r)\bar f(u,v)-r\geq Z'\bar f(u,v)-r,
$$

and division by $Z'$ gives the inequality.
:::

By (2) a lower bound for the shortened words gives one for the original words. By (3) a lower bound for two words gives one for the words
that remain when $r$ letters are deleted. The number $2r$ in (2) cannot be replaced by a smaller multiple of $r$. For example, let $a$ and
$b$ be different letters, let $1\leq r\leq n$, and let $u'=a^n$, $u=a^nb^r$, and $v=v'=b^n$. Then $m(u,v)=r$ and $\bar f(u',v')=1$, while
$\bar f(u,v)=1-2r/(2n+r)$, and $|u|+|v|=2n+r$.

(sec-words-with-letters-replaced-by-blocks)=
## Words with letters replaced by blocks

Let every letter of two words be replaced by a block of a fixed length $L$, such that blocks for different letters are far from each other.
{prf:ref}`lem-distance-of-expanded-words` below bounds the distance of the two long words from below by that of the short ones. The
following lemma is needed in its proof. It turns numbers that measure how much two blocks are matched into an ordered matching between the
short words.

:::{prf:lemma} Weights on a staircase
:label: lem-weights-on-a-staircase

Let $a,b\geq1$, let $\alpha=\alpha_1\cdots\alpha_a$ and $\beta=\beta_1\cdots\beta_b$ be words over a set $\Lambda$ with the letters
$\alpha_k$ and $\beta_l$, and let $(k_1,l_1),\dots,(k_r,l_r)$ be a staircase from $(1,1)$ to $(a,b)$. Let $w_1,\dots,w_r\geq0$ be real
numbers such that

1. $w_s=0$ for every $s$ with $\alpha_{k_s}\neq\beta_{l_s}$;
1. for $1\leq k\leq a$ the sum of the numbers $w_s$ with $k_s=k$ is at most $1$, and for $1\leq l\leq b$ the sum of the numbers $w_s$ with
   $l_s=l$ is at most $1$.

Then $w_1+\dots+w_r\leq m(\alpha,\beta)$.
:::

:::{prf:proof}
Let $W_s=w_1+\dots+w_s$ for $0\leq s\leq r$, and let $W=W_r$. We may assume that $W>0$. Let $N\geq1$ be the integer with $N-1<W\leq N$. For
$0\leq n<N$ we have $0<W-n\leq W$. The intervals $(W_{s-1},W_s]$ with $1\leq s\leq r$ are disjoint, and their union is $(0,W]$. So there is
exactly one index $s(n)$ with $W_{s(n)-1}<W-n\leq W_{s(n)}$. Then $w_{s(n)}>0$, and by (1) the letters $\alpha_{k_{s(n)}}$ and
$\beta_{l_{s(n)}}$ are equal.

Let $0\leq n'<n<N$, and let $s=s(n)$ and $s'=s(n')$. Since $W-n<W-n'$, we have $s\leq s'$, and

$$
w_s+w_{s+1}+\dots+w_{s'}=W_{s'}-W_{s-1}>(W-n')-(W-n)=n-n'\geq1.
$$

Suppose that $k_s=k_{s'}$. The numbers $k_1,\dots,k_r$ do not decrease, and so $k_e=k_s$ for $s\leq e\leq s'$. By (2) the sum on the left is
at most $1$, a contradiction. So $k_s<k_{s'}$, and in the same way $l_s<l_{s'}$. Hence the $N$ pairs $(k_{s(n)},l_{s(n)})$ with $0\leq n<N$
form an ordered matching between $\alpha$ and $\beta$, and $W\leq N\leq m(\alpha,\beta)$.
:::

The lemma is also a consequence of the Hoffman–Kruskal theorem (compare {prf:ref}`thm-hoffman-kruskal-theorem`(2)). Let $S$ be the set of
the indices $s$ with $\alpha_{k_s}=\beta_{l_s}$. The conditions on the numbers $w_s$ with $s\in S$ are the inequalities $-w_s\leq0$ and the
$a+b$ inequalities in (2). They describe a compact set that contains $0$. In each of the latter inequalities the indices $s$ that occur are
consecutive elements of $S$. So the matrix of the inequalities is totally unimodular (compare
{prf:ref}`thm-total-unimodularity-of-incidence-matrices`(4) and {prf:ref}`prop-operations-on-totally-unimodular-matrices`), and the sum of
the numbers $w_s$ attains its maximum at a point with integral coordinates. At this point every $w_s$ is $0$ or $1$, and the pairs
$(k_s,l_s)$ with $w_s=1$ form an ordered matching between $\alpha$ and $\beta$.

:::{prf:lemma} Distance of expanded words
:label: lem-distance-of-expanded-words

Let $a,b\geq1$, and let $\alpha=\alpha_1\cdots\alpha_a$ and $\beta=\beta_1\cdots\beta_b$ be words over a set $\Lambda$ with the letters
$\alpha_i$ and $\beta_j$. Let $L\geq1$ be an integer, and let $U_1,\dots,U_a$ and $V_1,\dots,V_b$ be words of length $L$ over a set $A$. Let
$D>0$ and $0\leq h\leq1$ be real numbers.

1. Suppose that $\bar f(x,y)\geq h$ for all $i$ and $j$ with $\alpha_i\neq\beta_j$, every factor $x$ of $U_i$ with $|x|\geq L/D$, and every
   factor $y$ of $V_j$ with $|y|\geq L/D$. Then

   $$
     \bar f(U_1\cdots U_a,\,V_1\cdots V_b)\geq h\Big(\bar f(\alpha,\beta)-\frac2D\Big).
   $$
1. Suppose that $\bar f(x,y)\geq h$ for all $i$ and $j$, every factor $x$ of $U_i$ with $|x|\geq L/D$, and every factor $y$ of $V_j$ with
   $|y|\geq L/D$. Let $x$ be a factor of $U_1\cdots U_a$ and $y$ a factor of $V_1\cdots V_b$ that are not both empty. Then

   $$
     \bar f(x,y)\geq h\Big(1-\frac2D-\frac{6L}{D(|x|+|y|)}\Big).
   $$

   In particular, $\bar f(x,y)\geq h(1-4/D)$ if $|x|+|y|\geq3L$, and so if $|x|\geq2L$ and $|y|\geq2L$.
:::

:::{prf:proof}
For all words $x$ and $y$ we have $\Delta(x,y)\geq\big||x|-|y|\big|=|x|+|y|-2\min(|x|,|y|)$ by
{prf:ref}`prop-insertion-deletion-distance-is-a-metric`(1). This number is not negative, and $0\leq h\leq1$. So

$$
\Delta(x,y)\geq h\big(|x|+|y|\big)-2h\min(|x|,|y|).
$$ (eq-defect-of-any-cell)

Let $x$ be a factor of $U_i$ and $y$ a factor of $V_j$, where $\alpha_i\neq\beta_j$ in the situation of (1), and where $i$ and $j$ are
arbitrary in the situation of (2). Then

$$
\Delta(x,y)\geq h\big(|x|+|y|\big)-\frac{2hL}{D}.
$$ (eq-defect-of-an-incompatible-cell)

If $|x|\geq L/D$ and $|y|\geq L/D$, then $\bar f(x,y)\geq h$ by assumption, and this holds even without the last term. Otherwise
$\min(|x|,|y|)<L/D$, and it follows from {eq}`eq-defect-of-any-cell`.

(1) Let $u=U_1\cdots U_a$ and $v=V_1\cdots V_b$. By {prf:ref}`prop-ordered-matchings-of-words`(4) there is a cutting of these concatenations
with a staircase $(k_1,l_1),\dots,(k_r,l_r)$, where $r=a+b-1$, and with cells $(x_1,y_1),\dots,(x_r,y_r)$ such that
$\Delta(u,v)=\sum_{s=1}^r\Delta(x_s,y_s)$. Here $x_s$ is a factor of $U_{k_s}$ and $y_s$ is a factor of $V_{l_s}$. Let $S$ be the set of the
indices $s$ with $\alpha_{k_s}=\beta_{l_s}$. We use {eq}`eq-defect-of-any-cell` for $s\in S$ and {eq}`eq-defect-of-an-incompatible-cell` for
$s\notin S$. Since the lengths of all words $x_s$ and $y_s$ add up to $(a+b)L$, and since there are fewer than $a+b$ cells,

$$
\Delta(u,v)\geq h(a+b)L-\frac{2h(a+b)L}{D}-2h\sum_{s\in S}\min(|x_s|,|y_s|).
$$

Let $w_s=\min(|x_s|,|y_s|)/L$ for $s\in S$ and $w_s=0$ for $s\notin S$. For $1\leq k\leq a$ the lengths of the words $x_s$ with $k_s=k$ add
up to $|U_k|=L$, and so the numbers $w_s$ with $k_s=k$ add up to at most $1$. In the same way the numbers $w_s$ with $l_s=l$ add up to at
most $1$ for $1\leq l\leq b$. By {prf:ref}`lem-weights-on-a-staircase`

$$
\sum_{s\in S}\min(|x_s|,|y_s|)=L\sum_{s=1}^rw_s\leq L\,m(\alpha,\beta).
$$

Hence

$$
\Delta(u,v)\geq hL\Big(a+b-2m(\alpha,\beta)-\frac{2(a+b)}{D}\Big)=hL(a+b)\Big(\bar f(\alpha,\beta)-\frac2D\Big),
$$

and division by $|u|+|v|=(a+b)L$ gives (1).

(2) Let $Z=|x|+|y|$. The word $x$ is a concatenation $X_1\cdots X_{a'}$ with $a'\geq1$ in which every $X_k$ is a factor of one of the words
$U_i$ and $|X_k|=L$ for $1<k<a'$. Indeed, if $x$ is empty, let $a'=1$ and $X_1=\varepsilon$. Otherwise $x$ consists of the letters of
$U_1\cdots U_a$ in an interval of places, and we take the parts of $x$ in the consecutive words $U_i$ that this interval meets. In the same
way $y=Y_1\cdots Y_{b'}$, where every $Y_l$ is a factor of one of the words $V_j$ and $|Y_l|=L$ for $1<l<b'$. By
{prf:ref}`prop-ordered-matchings-of-words`(4) and (5) there is a cutting of $X_1\cdots X_{a'}$ and $Y_1\cdots Y_{b'}$ with $r\leq Z/L+3$
cells $(x_1,y_1),\dots,(x_r,y_r)$ and $\Delta(x,y)=\sum_{s=1}^r\Delta(x_s,y_s)$. Every $x_s$ is a factor of one of the words $U_i$, and
every $y_s$ is a factor of one of the words $V_j$. By {eq}`eq-defect-of-an-incompatible-cell`

$$
\Delta(x,y)\geq hZ-\frac{2hLr}{D}\geq hZ-\frac{2hZ}{D}-\frac{6hL}{D},
$$

and division by $Z$ gives the first inequality. If $Z\geq3L$, then $6L/(DZ)\leq2/D$.
:::

In (1) the words $U_1\cdots U_a$ and $V_1\cdots V_b$ arise from $\alpha$ and $\beta$ when every letter is replaced by a block of length $L$.
The same letter can be replaced by different blocks at different places, and nothing is assumed about blocks that stand for the same letter.
In (2) the words $\alpha$ and $\beta$ play no role: if all blocks of the first word are far from all blocks of the second one, on all
factors that are not too short, then the same holds for all sufficiently long factors of the two concatenations.

:::{prf:proposition} Repeated letters
:label: prop-distance-of-repeated-letters

Let $\Lambda$ and $A$ be sets, let $L\geq1$ be an integer, and let $c$ be a map that takes every element of $\Lambda$ to a word of length
$L$ over $A$. For a word $\alpha=\alpha_1\cdots\alpha_a$ over $\Lambda$ let $c(\alpha)=c(\alpha_1)\cdots c(\alpha_a)$. Let $\alpha$ and
$\beta$ be words over $\Lambda$.

1. The words $c(\alpha)$ and $c(\beta)$ satisfy

   $$
     \begin{aligned}
     m\big(c(\alpha),c(\beta)\big)&\geq L\,m(\alpha,\beta),\\
     \Delta\big(c(\alpha),c(\beta)\big)&\leq L\,\Delta(\alpha,\beta),\\
     \bar f\big(c(\alpha),c(\beta)\big)&\leq\bar f(\alpha,\beta).
     \end{aligned}
   $$
1. If the words $c(\lambda)$ and $c(\mu)$ have no letter in common for all $\lambda,\mu\in\Lambda$ with $\lambda\neq\mu$, then equality
   holds in all three inequalities of (1).
1. Let $\alpha^{(L)}=\alpha_1^L\cdots\alpha_a^L$ be the word that arises from $\alpha$ when every letter is repeated $L$ times. Then

   $$
     m\big(\alpha^{(L)},\beta^{(L)}\big)=L\,m(\alpha,\beta),\qquad\bar f\big(\alpha^{(L)},\beta^{(L)}\big)=\bar f(\alpha,\beta).
   $$
:::

:::{prf:proof}
(1) Let $M$ be an ordered matching between $\alpha$ and $\beta$ with $m(\alpha,\beta)$ elements. For $(i,j)\in M$ and $1\leq e\leq L$ the
letters of $c(\alpha)$ and $c(\beta)$ with the numbers $(i-1)L+e$ and $(j-1)L+e$ are both equal to the letter number $e$ of the word
$c(\alpha_i)=c(\beta_j)$. These pairs of numbers form an ordered matching with $L\,m(\alpha,\beta)$ elements. The words $c(\alpha)$ and
$c(\beta)$ have the lengths $L|\alpha|$ and $L|\beta|$, and so the inequalities for $\Delta$ and $\bar f$ follow.

(2) If $\alpha$ or $\beta$ is empty, then $m(c(\alpha),c(\beta))=0=m(\alpha,\beta)$, and there is equality in (1) because of the lengths of
the words. Let both words be nonempty. If $\alpha_i\neq\beta_j$, then a nonempty factor of $c(\alpha_i)$ and a nonempty factor of
$c(\beta_j)$ have no letter in common, and their normalised distance is $1$ by {prf:ref}`prop-insertion-deletion-distance-is-a-metric`(3).
So {prf:ref}`lem-distance-of-expanded-words`(1) can be applied to the words $c(\alpha_i)$ and $c(\beta_j)$ with $h=1$ and with every $D>0$.
Hence $\bar f(c(\alpha),c(\beta))\geq\bar f(\alpha,\beta)-2/D$ for every $D>0$, and so $\bar f(c(\alpha),c(\beta))\geq\bar f(\alpha,\beta)$.
By (1) there is equality. As the sums of the lengths are $L(|\alpha|+|\beta|)$ and $|\alpha|+|\beta|$, there is equality in the other two
inequalities as well.

(3) This is (2) for $A=\Lambda$ and $c(\lambda)=\lambda^L$.
:::

When whole words are repeated, the distance can become smaller. By {prf:ref}`prop-ordered-matchings-of-words`(3) $\bar f(u^n,v^n)\leq\bar
f(u,v)$ for all words $u$ and $v$ and all $n\geq1$, but for $u=ab$ and $v=ba$ the left side is $1/(2n)$ and the right side is $1/2$
({prf:ref}`ex-distances-of-short-words`(2)).

% history

In 1965 Levenshtein studied binary codes that correct deletions and insertions of digits {cite:p}`Levenshtein1965`. In analogy with the
Hamming distance he defined a metric for these errors, and he used it to state when a code corrects a given number of them. A survey of
Haeupler and Shahrasbi says that the study of codes for errors of this kind was initiated by him (Section 1.2, p. 2 of the arXiv version of
{cite}`HaeuplerShahrasbi2021`). Wagner and Fischer considered in 1974 the least cost of a sequence of edit operations that leads from one
word to another, where the operations are the change, the deletion, and the insertion of one letter. They computed it in a time proportional
to the product of the lengths of the words, and they named the computation of longest common subsequences as an application
{cite:p}`WagnerFischer1974`. Barbay and Pérez-Lantero report the operations and the bound for the time (p. 1 of the arXiv version of
{cite}`BarbayPerezLantero2018`).

The distance of this page is the case in which deletions and insertions cost $1$ and changes cost $2$ (p. 2 of the arXiv version of
{cite}`BringmannKuennemann2015`). Bringmann and Künnemann write it as the number of the letters outside a longest common subsequence, and
show for binary words that it adds up over a suitable partition of one word when the other one is a concatenation (Section 4, with Claim
4.4, p. 12 of the arXiv version of {cite}`BringmannKuennemann2015`). Cheng, Guruswami, Haeupler, and Li define it by insertions and
deletions, and note the formula with the longest common subsequence (Section 3.1, p. 9 of the arXiv version of
{cite}`ChengGuruswamiHaeuplerLi2023`).

In ergodic theory the normalised distance was introduced by Feldman in 1976 {cite:p}`Feldman1976`, and it is now called $\bar f$ (Section
2.5, p. 537 of {cite}`GerberKunde2025`). For each of the three cases of zero, finite positive, and infinite entropy, Feldman found ergodic
maps that preserve a probability measure, belong to this case, and are not Kakutani equivalent (p. 529 of {cite}`GerberKunde2025`). One of
his constructions starts from the observation that no two of the words in {prf:ref}`ex-distances-of-short-words`(4) can be matched very well
(Section 6, p. 556 of {cite}`GerberKunde2025`). The distance is also a tool in the memoir of Ornstein, Rudolph, and Weiss on the equivalence
of measure-preserving maps {cite:p}`OrnsteinRudolphWeiss1982`. Gerber and Kunde note that $\bar f$ need not satisfy the triangle inequality
for words of different lengths, and they collect the properties under deletions and decompositions, which according to them were already
used by Feldman and in this memoir (Facts 10–12, pp. 537–538 of {cite}`GerberKunde2025`).

A lower bound for words in which letters are replaced by blocks of one length $L$ is given by Gerber and Kunde, with a proof that uses ideas
of Ornstein, Rudolph, and Weiss (Lemma 14, p. 538 of {cite}`GerberKunde2025`). In their lemma $R\geq2$ and $0<\alpha<1/7$, the blocks for
different letters have the normalised distance at least $\alpha$ on factors of length at least $L/R$, and the normalised distance of the
long words is greater than $\alpha$ times that of the short words, minus $1/R$. {prf:ref}`lem-distance-of-expanded-words` is from a preprint
of Lupini of December 2026, which has not been refereed (Lemma 3.1, p. 8 of {cite}`LupiniFiveTorus2026`). It admits all bounds $h$ up to
$1$, and its loss $2h/D$ is proportional to $h$. The preprint states the second part for factors that have at least twice the length of the
blocks. It uses the integrality of the polytope of matchings of a bipartite graph where this page uses
{prf:ref}`lem-weights-on-a-staircase`. The equality for repeated letters in {prf:ref}`prop-distance-of-repeated-letters` is from the same
preprint (proof of Proposition 3.3, p. 10 of {cite}`LupiniFiveTorus2026`).
