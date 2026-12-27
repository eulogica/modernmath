(sec-prefix-free-codes)=
# Prefix-free and uniquely decodable codes

A prefix-free code is a set of finite words on a finite alphabet in which no word is a prefix of a different word. Such a code, when it does not contain the empty word, can be decoded in only one way, and the lengths of its words satisfy Kraft's inequality. The same bound on the lengths holds for every finite uniquely decodable code.

For example, on the alphabet with the two letters $0$ and $1$, the code whose words are $0$, $10$, and $11$ is prefix-free. The code whose words are $0$, $01$, and $10$ is not, because $0$ is a prefix of $01$. It is not uniquely decodable either: the sequences $(0,10)$ and $(01,0)$ are different, and both concatenate to the word $010$. The code whose only word is the empty word is prefix-free, but the sequence with that one term and the sequence with that term twice both concatenate to the empty word.

This page contains the following statements.

* {prf:ref}`def-words`: alphabets, words, concatenation, prefixes, and codes.
* {prf:ref}`def-prefix-free`: prefix-free codes.
* {prf:ref}`def-uniquely-decodable`: uniquely decodable codes.
* {prf:ref}`lem-uniquely-decodable-no-empty`: a uniquely decodable code does not contain the empty word.
* {prf:ref}`thm-prefix-free-uniquely-decodable`: a prefix-free code that does not contain the empty word is uniquely decodable.
* {prf:ref}`lem-words-of-given-length`: the number of words of a given length.
* {prf:ref}`thm-kraft`: Kraft's inequality, for a finite or an arbitrary prefix-free code.
* {prf:ref}`thm-kraft-mcmillan`: the Kraft–McMillan inequality, for a finite uniquely decodable code.

:::{prf:definition} Words and codes
:label: def-words

Let $A$ be a finite set, called an *alphabet*; its elements are *letters*. A *word* on $A$ is a finite sequence of letters. The *length* $|w|$ of a word $w$ is the number of terms of that sequence. The *empty word* $\varepsilon$ is the sequence with no terms, so $|\varepsilon|=0$. The *concatenation* of words $u$ and $v$ is the word $uv$ obtained by writing the letters of $v$ after those of $u$. Concatenation is associative, and $u\varepsilon=\varepsilon u=u$, as one sees by comparing letters. The concatenation of a finite sequence $(u_1,\ldots,u_m)$ of words, where $m\geq 0$, is the word $u_1\cdots u_m$; when $m=0$, this concatenation is $\varepsilon$. A word $u$ is a *prefix* of a word $v$ when $v=uz$ for some word $z$. In particular $u$ is a prefix of $u$, and $\varepsilon$ is a prefix of every word. If $u$ and $v$ are both prefixes of one word and $|u|\leq|v|$, then $u$ is a prefix of $v$, because the letters of $u$ are the first $|u|$ letters of that word, and hence the first $|u|$ letters of $v$. A *code* on $A$ is a set of words on $A$. These are the words of {prf:ref}`def-formal-language`, where the set $A$ need not be finite, and a code is a language in the sense of that definition. If $S$ is a finite set, $|S|$ denotes the number of its elements.
:::

:::{prf:definition} Prefix-free code
:label: def-prefix-free

A code $C$ on an alphabet $A$ is *prefix-free* when, for all words $u,v\in C$, if $u$ is a prefix of $v$, then $u=v$.
:::

:::{prf:definition} Uniquely decodable code
:label: def-uniquely-decodable

A code $C$ on an alphabet $A$ is *uniquely decodable* when the following holds. If $(u_1,\ldots,u_m)$ and $(v_1,\ldots,v_n)$ are finite sequences of words belonging to $C$, with $m,n\geq 0$, and if $u_1\cdots u_m=v_1\cdots v_n$, then $m=n$ and $u_i=v_i$ for every $i$ with $1\leq i\leq m$.
:::

:::{prf:lemma} Uniquely decodable codes exclude the empty word
:label: lem-uniquely-decodable-no-empty

Let $C$ be a uniquely decodable code. Then $\varepsilon\notin C$.
:::

:::{prf:proof}
Suppose that $\varepsilon\in C$. The sequences $(\varepsilon)$ and $(\varepsilon,\varepsilon)$ consist of words of $C$. Both concatenate to $\varepsilon$, and the sequences are different. This contradicts {prf:ref}`def-uniquely-decodable`.
:::

:::{prf:theorem} Prefix-free codes are uniquely decodable
:label: thm-prefix-free-uniquely-decodable

Let $C$ be a prefix-free code on an alphabet $A$, and assume $\varepsilon\notin C$. Then $C$ is uniquely decodable.
:::

:::{prf:proof}
Let $(u_1,\ldots,u_m)$ and $(v_1,\ldots,v_n)$ be finite sequences of words of $C$, with $m,n\geq 0$, and with $u_1\cdots u_m=v_1\cdots v_n$. The claim $m=n$ and $u_i=v_i$ for all $i$ is proved by induction on $m$.

If $m=0$, the common concatenation is $\varepsilon$. If $n\geq 1$, then $v_1$ is a prefix of $\varepsilon$. Since $\varepsilon\notin C$, the word $v_1$ is not $\varepsilon$, so it has a letter, and it cannot be a prefix of $\varepsilon$. Thus $n=0$.

Now let $m\geq 1$, and assume the claim known when the first sequence has $m-1$ terms. The same argument, with the two sequences exchanged, gives $n\geq 1$: otherwise $u_1$ would be a nonempty prefix of $\varepsilon$. Let $w$ be the common concatenation. Both $u_1$ and $v_1$ are prefixes of $w$, so one of them is a prefix of the other, by {prf:ref}`def-words`. Since $C$ is prefix-free, $u_1=v_1$. The concatenation $w$ is the letters of $u_1$ followed by the letters of $u_2\cdots u_m$, and equally the letters of $v_1$ followed by the letters of $v_2\cdots v_n$. Deleting the common block of letters of $u_1$ leaves

$$
u_2\cdots u_m=v_2\cdots v_n.
$$

The sequence $(u_2,\ldots,u_m)$ has $m-1$ terms. By the inductive hypothesis it equals $(v_2,\ldots,v_n)$, and therefore $(u_1,\ldots,u_m)$ equals $(v_1,\ldots,v_n)$.
:::

:::{prf:lemma} The number of words of a given length
:label: lem-words-of-given-length

Let $A$ be an alphabet with $D$ elements, and assume $D\geq 1$. For every integer $n\geq 0$ there are exactly $D^n$ words on $A$ of length $n$. If $w$ is a word of length $\ell$ and $L\geq\ell$ is an integer, then exactly $D^{L-\ell}$ words of length $L$ have $w$ as a prefix.
:::

:::{prf:proof}
There is one word of length $0$, namely $\varepsilon$, and $D^0=1$. A word of length $n+1$ is uniquely a word of length $n$ followed by one letter, and $A$ has $D$ letters, so the number of words of length $n+1$ is $D$ times the number of words of length $n$. By induction on $n$, there are $D^n$ words of length $n$.

If $|w|=\ell$ and $L\geq\ell$, the words of length $L$ that have $w$ as a prefix are exactly the words $wz$ with $|z|=L-\ell$, and there are $D^{L-\ell}$ choices of $z$.
:::

:::{prf:theorem} Kraft's inequality
:label: thm-kraft

Let $A$ be an alphabet with $D$ elements, and assume $D\geq 1$. Let $C$ be a prefix-free code on $A$. Then

$$
\sum_{w\in C} D^{-|w|}\leq 1.
$$

The sum of a family of nonnegative real numbers is the least upper bound of the sums of its finite subfamilies. If $C$ is finite, the sum is the ordinary finite sum.
:::

:::{prf:proof}
First let $C$ be finite. If $C$ is empty, the sum is $0$. Otherwise let $L$ be the greatest length of a word of $C$, and for each $w\in C$ let $E(w)$ be the set of words of length $L$ that have $w$ as a prefix. By {prf:ref}`lem-words-of-given-length`, $|E(w)|=D^{L-|w|}$, and there are $D^L$ words of length $L$.

The sets $E(w)$ are pairwise disjoint. If a word $z$ of length $L$ lay in $E(w)$ and in $E(w')$, then $w$ and $w'$ would both be prefixes of $z$, so one of them would be a prefix of the other. Since $C$ is prefix-free, $w=w'$. Each $E(w)$ is contained in the set of words of length $L$, so

$$
\sum_{w\in C} D^{L-|w|}=\sum_{w\in C}|E(w)|\leq D^L.
$$

Since $D\geq 1$, one has $D^L\geq 1$. Dividing by $D^L$ gives $\sum_{w\in C} D^{-|w|}\leq 1$.

Now let $C$ be an arbitrary prefix-free code, and let $F$ be a finite subset of $C$. If $u,v\in F$ and $u$ is a prefix of $v$, then the same holds in $C$, so $u=v$. Thus $F$ is prefix-free. By the finite case, the sum of $D^{-|w|}$ over $w\in F$ is at most $1$. Every finite subsum is at most $1$, so the least upper bound of those subsums is at most $1$.
:::

:::{prf:theorem} Kraft–McMillan inequality
:label: thm-kraft-mcmillan

Let $A$ be an alphabet with $D$ elements, and assume $D\geq 1$. Let $C$ be a finite uniquely decodable code on $A$. Then

$$
\sum_{w\in C} D^{-|w|}\leq 1.
$$
:::

:::{prf:proof}
If $C$ is empty, the sum is $0$. Assume that $C$ is not empty, and set $K=\sum_{w\in C} D^{-|w|}$. By {prf:ref}`lem-uniquely-decodable-no-empty`, $\varepsilon\notin C$, so every word of $C$ has length at least $1$. Let $M$ be the greatest length of a word of $C$. Then $M\geq 1$.

Fix an integer $r\geq 1$. Expanding the power gives

$$
K^r=\sum_{w_1\in C}\cdots\sum_{w_r\in C} D^{-(|w_1|+\cdots+|w_r|)}.
$$

For an ordered $r$-tuple $(w_1,\ldots,w_r)$ of words of $C$, the concatenation $x=w_1\cdots w_r$ has length $|w_1|+\cdots+|w_r|$. Each length lies between $1$ and $M$, so $r\leq|x|\leq rM$. Let $T$ be the set of all such concatenations. Distinct tuples give distinct concatenations, by {prf:ref}`def-uniquely-decodable`, and therefore

$$
K^r=\sum_{x\in T} D^{-|x|}.
$$

Group the words of $T$ by length. For each integer $s$ with $r\leq s\leq rM$, let $T_s$ be the set of words in $T$ of length $s$. By {prf:ref}`lem-words-of-given-length` there are $D^s$ words of length $s$ on $A$, so $|T_s|\leq D^s$ and

$$
\sum_{x\in T_s} D^{-|x|}=|T_s|\,D^{-s}\leq 1.
$$

The integers $s$ from $r$ to $rM$ number $rM-r+1$. Since $r\geq 1$, this number is at most $rM$. Adding the bounds for each length gives $K^r\leq rM$.

It remains to rule out $K>1$. The inequality $(1+\delta)^n\geq 1+n\delta+n(n-1)\delta^2/2$, for $\delta\geq 0$ and every integer $n\geq 0$, holds for $n=0$ and $n=1$, and if it holds for some $n$ then

$$
\begin{aligned}
(1+\delta)^{n+1}
&=(1+\delta)(1+\delta)^n\\
&\geq(1+\delta)\Bigl(1+n\delta+\frac{n(n-1)}{2}\delta^2\Bigr)\\
&=1+(n+1)\delta+\frac{(n+1)n}{2}\delta^2+\frac{n(n-1)}{2}\delta^3\\
&\geq 1+(n+1)\delta+\frac{(n+1)n}{2}\delta^2,
\end{aligned}
$$

where the last step uses $\delta\geq 0$. Thus the inequality holds for every $n\geq 0$, by induction.

Suppose $K>1$, and set $\delta=K-1>0$ and $\rho=1/K$, so that $\rho=1/(1+\delta)$ and $0<\rho<1$. For every integer $n\geq 2$,

$$
(1+\delta)^n\geq\frac{n(n-1)}{2}\delta^2,
$$

and therefore

$$
n\rho^n=\frac{n}{(1+\delta)^n}\leq\frac{2}{\delta^2(n-1)}.
$$

Choose an integer $r\geq 2$ large enough that $2/(\delta^2(r-1))<1/M$. Then $r\rho^r<1/M$, so $K^r>rM$, which contradicts $K^r\leq rM$. Hence $K\leq 1$.
:::

% history

Kraft derived the inequality in his thesis of 1949, for finite codes on the alphabet with two letters in which no word begins with a
shorter one. He counted the sequences of a given length that begin with a word of the code, and he credited this analysis to
Redheffer (pp. 20–22 and 26 of {cite}`Kraft1949`). The proof of {prf:ref}`thm-kraft` uses the same count. McMillan proved
in 1956 that the lengths of the words of every uniquely decodable code satisfy the inequality {cite:p}`McMillan1956`, as MacKay reports; for
this reason MacKay finds the name of Kraft and McMillan more accurate than that of Kraft alone (Section 5.2, p. 95 of {cite}`MacKay2003`).

In the lecture notes of Gallager, Kraft's inequality is the theorem that a prefix-free code with given lengths of its words exists
if and only if the lengths satisfy the inequality (Theorem 2.3.1, p. 22 of {cite}`Gallager2006`). {prf:ref}`thm-kraft` is one
half of this statement; the other half is not treated on this page. MacKay and Gallager state the inequality for finite codes on the alphabet with two letters. Here
the alphabet has any finite number of letters, and {prf:ref}`thm-kraft` includes infinite codes, as in Mathlib. The proof of
{prf:ref}`thm-kraft-mcmillan`, which compares a power of the sum with the number of the words of each length, is the
one in MacKay's book (Section 5.2, p. 95 of {cite}`MacKay2003`). What is called a prefix-free code here and in Gallager's
notes is called a prefix code by MacKay (Section 5.1, p. 92 of {cite}`MacKay2003`).

% formalisation-note

The statements are formalised in Mathlib, in the folder `InformationTheory/Coding`, by Elazar Gershuni, for words on an arbitrary type; the inequalities assume that the alphabet is finite and nonempty. {prf:ref}`lem-words-of-given-length` is not linked to Mathlib here.
