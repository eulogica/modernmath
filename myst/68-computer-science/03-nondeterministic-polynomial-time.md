(sec-nondeterministic-polynomial-time)=
# Nondeterministic polynomial time


A decision problem belongs to the class NP if exactly the instances with a positive answer have a certificate of polynomial length that an
algorithm checks in polynomial time; the class P consists of the decision problems that an algorithm decides in polynomial time.

For example, a prime number $p$ has a certificate that consists of an integer whose order modulo $p$ is $p-1$, the prime factors of $p-1$,
and certificates of the same kind for these factors. For $p=7$ one may take the integer $3$, since $3^6\equiv1$, $3^3\equiv6$, and
$3^2\equiv2$ modulo $7$, the factors $2$ and $3$ of $6$, the integer $2$, whose order modulo $3$ is $2$, and the trivial certificate of $2$.
Written as a list of lists of integers, the certificate is

$$
\bigl((7,3,2,3),(3,2,2),(2,1)\bigr),
$$

and it is checked by a few multiplications modulo $7$ and modulo $3$. In general such a list has a length that is bounded by a polynomial in
the number of binary digits of $p$, so the prime numbers form a set in NP.

This page contains, as its main results, the certificates of primality ({prf:ref}`prop-primality-certificates`); the computation in
polynomial time of greatest common divisors, modular powers, Chinese remainders, determinants, ranks, and solutions of linear systems over
$\mathbb{Q}$ and over $\mathbb{Z}$ ({prf:ref}`prop-modular-polynomial-time`); bounds for the degree and the coefficients of the polynomial
computed by an arithmetic circuit ({prf:ref}`lem-circuit-degree-height`), and the detection of its nonvanishing by a point with small
coordinates and a prime number of polynomial length, which puts the circuits that compute a nonzero polynomial into NP
({prf:ref}`prop-circuit-nonvanishing`); and three completeness theorems, which are stated without proof: for satisfiability
({prf:ref}`thm-cook-levin`), for $3$-colourability ({prf:ref}`thm-three-colouring-complete`), and, under metric reductions, for the maximum
satisfying assignment and for the clique number ({prf:ref}`thm-krentel-complete`).

It also contains the encoding of integers and of finite lists by words ({prf:ref}`def-data-encoding`); rules for the construction of
functions that are computable in polynomial time ({prf:ref}`lem-polynomial-time-closure`) and the arithmetic of integers
({prf:ref}`prop-integer-arithmetic-polynomial-time`); the classes P and NP ({prf:ref}`def-np-problem`) and reductions in polynomial time
({prf:ref}`def-polynomial-time-reduction`) with their properties ({prf:ref}`prop-polynomial-time-reduction-properties`); Boolean formulas
and satisfiability ({prf:ref}`def-boolean-formula`); the $3$-colouring problem ({prf:ref}`def-three-colouring-problem`); machines with an
oracle and the classes $\mathsf{FP}^{\mathsf{NP}}$ and $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$ ({prf:ref}`def-oracle-classes`), for which
satisfiability may serve as the oracle ({prf:ref}`prop-oracle-satisfiability`); metric reductions ({prf:ref}`def-metric-reduction`) and
their composition ({prf:ref}`prop-metric-reduction-composition`); and arithmetic and Boolean circuits ({prf:ref}`def-arithmetic-circuit`).

**Conventions.** Machines are the stack machines of {prf:ref}`def-stack-machine`, and computation in time $t$ and in polynomial time is
meant in the sense of {prf:ref}`def-polynomial-time-computable`. A polynomial that bounds a number of steps or a length has coefficients in
$\mathbb{N}$; for such polynomials $q$ we have $q(m)\leq q(n)$ for $m\leq n$, and sums, products, and composites of such polynomials are
again such polynomials. For $m\in\mathbb{N}$ let $\ell(m)=|\mathrm{bin}(m)|$ be the number of binary digits of $m$, with $\mathrm{bin}$ as
in {prf:ref}`def-turing-computable-function`; so $\ell(0)=0$, $\ell(m)=\lfloor\log_2m\rfloor+1$ for $m\geq1$, and $m<2^{\ell(m)}$ for every
$m$. A set with an encoding over a finite alphabet ({prf:ref}`def-encoding-words`) is called an *encoded set*.

(sec-polynomial-time-with-lists)=
## Polynomial time with integers and lists

The algorithms of this page work with integers and with finite lists, which may contain lists again. They are written as words as follows.

:::{prf:definition} Data and their encoding
:label: def-data-encoding

Let $\mathcal{D}$ be the smallest set that contains $\mathbb{Z}$ and every finite sequence $(t_1,\dots,t_k)$, $k\geq0$, of elements of
$\mathcal{D}$; integers are not sequences, and $()$ is the empty sequence. The elements of $\mathcal{D}$ are called *data*. Let
$\Sigma=\{\mathtt{0},\mathtt{1},\mathtt{+},\mathtt{-},\mathtt{[},\mathtt{]}\}$. The word $\langle t\rangle\in\Sigma^*$ of a datum $t$ is
defined by

$$
\langle x\rangle=\mathtt{+}\,\mathrm{bin}(x)\quad\text{if }x\geq0,\qquad\langle x\rangle=\mathtt{-}\,\mathrm{bin}(-x)\quad\text{if }x<0
$$

for $x\in\mathbb{Z}$, and by $\langle(t_1,\dots,t_k)\rangle=\mathtt{[}\,\langle t_1\rangle\cdots\langle t_k\rangle\,\mathtt{]}$ for data
$t_1,\dots,t_k$. The *size* of $t$ is the length $|\langle t\rangle|$; so the size of an integer $x$ is $1+\ell(|x|)$.

Objects are identified with data as follows. An integer, and in particular a natural number, is identified with itself; a rational number
$c$ with the pair $(a,b)$ of integers with $b\geq1$, $\gcd(a,b)=1$, and $c=a/b$; a matrix $A=(a_{ij})\in M_{m,n}(\mathbb{Z})$ with the
sequence $(m,n,a_{11},\dots,a_{1n},a_{21},\dots,a_{mn})$ of its numbers of rows and of columns and of its entries, row by row; a matrix over
$\mathbb{Q}$ in the same way, its entries being pairs; a vector of $\mathbb{Z}^m$ or of $\mathbb{Q}^m$ with the matrix with one column; a
finite graph $G$ with $V(G)=\{1,\dots,n\}$, $n\in\mathbb{N}$, with $(n,a_{11},\dots,a_{1n},\dots,a_{nn})$, where $a_{ij}=1$ if $ij$ is an
edge and $a_{ij}=0$ otherwise; and a tuple or a finite sequence of objects with the sequence of their data. A set $X$ of objects that are
identified in this way with data is encoded by $x\mapsto\langle x\rangle$; this depends on the set, since for example the integer $3$ is the
datum $3$ as an element of $\mathbb{Z}$ and the datum $(3,1)$ as an element of $\mathbb{Q}$. When $\{0,1\}$ is the set of values of a test
or of a characteristic function, it is instead encoded by the words $\mathtt{0}$ and $\mathtt{1}$ of length one.
:::

For example, $\langle6\rangle=\mathtt{+011}$, $\langle-1\rangle=\mathtt{-1}$, $\langle0\rangle=\mathtt{+}$, the rational number $-\frac12$
has the word $\mathtt{[-1+01]}$, and $\langle(2,())\rangle=\mathtt{[+01[]]}$. By {prf:ref}`lem-polynomial-time-closure`(5) the map
$t\mapsto\langle t\rangle$ is injective, so that it is an encoding of $\mathcal{D}$ over $\Sigma$, and so is its restriction to every set of
data.

:::{prf:lemma} Rules for computation in polynomial time
:label: lem-polynomial-time-closure

Let $X$, $Y$, and $Z$ be sets with encodings $e_X$, $e_Y$, and $e_Z$ over finite alphabets, and let a product of two of them carry the
encoding of {prf:ref}`prop-encodings-examples`(2).

1. If $f\colon X\to Y$ is computable in polynomial time, there is a polynomial $q$ with $|e_Y(f(x))|\leq q(|e_X(x)|)$ for every $x\in X$. If
   $Y$ is finite and $e'_Y$ is another encoding of $Y$ over a finite alphabet, the identity of $Y$ is computable in polynomial time with
   respect to $e_Y$ and $e'_Y$.
1. The constant maps $X\to Y$ and the projections $X\times Y\to X$ and $X\times Y\to Y$ are computable in polynomial time. If $f\colon X\to
   Y$ and $g\colon X\to Z$ are computable in polynomial time, so is the map $x\mapsto(f(x),g(x))$ from $X$ to $Y\times Z$.
1. Let $p\colon X\to\{0,1\}$ and $f,g\colon X\to Y$ be computable in polynomial time. Then the map $h\colon X\to Y$ with $h(x)=f(x)$ if
   $p(x)=1$ and $h(x)=g(x)$ if $p(x)=0$ is computable in polynomial time.
1. Let $g\colon X\to Y$, $F\colon Y\to Y$, and $p\colon Y\to\{0,1\}$ be computable in polynomial time, and let $q$ be a polynomial. Suppose
   that for every $x\in X$ there is an integer $j$ with $0\leq j\leq q(|e_X(x)|)$ and $p(F^j(g(x)))=1$, and let $j(x)$ be the least such
   $j$. If $|e_Y(F^i(g(x)))|\leq q(|e_X(x)|)$ for all $x\in X$ and $0\leq i\leq j(x)$, then the map $x\mapsto F^{j(x)}(g(x))$ is computable
   in polynomial time.
1. The map $t\mapsto\langle t\rangle$ on $\mathcal{D}$ is injective, and the characteristic function of the set of its values is computable
   in polynomial time as a function on $\Sigma^*$, with the identity of $\Sigma^*$ as encoding. With the encodings of
   {prf:ref}`def-data-encoding`, the following maps are computable in polynomial time: the map $\mathcal{D}\times\mathcal{D}\to \mathcal{D}$
   that sends $(s,t)$ to the sequence $(s,t)$ of length two, and its inverse, from the set of sequences of length two to
   $\mathcal{D}\times\mathcal{D}$; the map $\mathcal{D}\to\{0,1\}$ that tests whether a datum is an integer; the map
   $\mathcal{D}\times\mathcal{D}\to\{0,1\}$ that tests whether $s=t$; and, on the set $\mathcal{S}$ of sequences $t=(t_1,\dots,t_k)$, the
   maps $t\mapsto k$, $(t,u)\mapsto(t_1,\dots,t_k,u)$ on $\mathcal{S}\times\mathcal{D}$, $(t,i)\mapsto t_i$ on the set of pairs
   $(t,i)\in\mathcal{S}\times\mathbb{Z}$ with $1\leq i\leq k$, and $t\mapsto(t_2,\dots,t_k)$ on the set of $t\in\mathcal{S}$ with $k\geq1$.
:::

:::{prf:proof}
We combine machines as in the proof of {prf:ref}`prop-polynomial-time-functions`(2): the stacks and the labels of the parts are made
disjoint, the variable takes values in the product of the sets of values of the variables of the parts, and a part is started by a jump to
its initial label. A machine that computes a function in time $t$ halts on an input of length $n$ after at most $t(n)$ steps, with the value
on its output stack, all its other stacks empty, and its variable at its initial value; so it can be started again. Moving the word of one
stack to an empty stack, by popping one letter into the variable and pushing it, reverses the word, and moving it twice keeps its order;
pushing each popped letter on two empty stacks and moving both words back gives two copies of a word. Each of these operations takes at most
a constant multiple of the length of the word plus a constant number of steps. In one step a machine executes every command of one statement
at most once, so a machine whose statements have at most $c$ commands adds at most $ct$ letters to its stacks in $t$ steps.

(1) If $f$ is computed in time $t$ by a machine with at most $c$ commands in each statement, the first claim holds with $q(n)=n+ct(n)$. If
$Y$ is finite, and not empty, as we may assume, let $m$ be the largest length of a word $e_Y(y)$. A machine whose variable ranges over the
words of length at most $m$ over the alphabet of $e_Y$ pops the letters of $e_Y(y)$ into its variable, which determines $y$, then pushes the
letters of $e'_Y(y)$, the last one first, and resets its variable. This takes a number of steps bounded by a constant.

(2) A constant map is computed by popping all letters of the input and pushing the letters of the constant word, in at most $|e_X(x)|+c'$
steps with a constant $c'$. The projection to $X$ moves the letters of the alphabet of $e_X$ to an auxiliary stack, discards the other
letters, and moves the kept letters back; the projection to $Y$ is analogous. For the last claim, the machine makes two copies of $e_X(x)$,
runs machines for $f$ and $g$ on them one after the other, and moves first $e_Z(g(x))$ and then $e_Y(f(x))$ twice onto its output stack, so
that $e_Y(f(x))$ stands on top; the letters are pushed as letters of the disjoint union of the alphabets. By (1) the lengths of $e_Y(f(x))$
and $e_Z(g(x))$ are bounded by polynomials in $|e_X(x)|$, so the number of steps is bounded by a polynomial.

(3) The machine copies $e_X(x)$, runs a machine for $p$ on the copy, pops the letter of its output into the variable, runs a machine for $f$
or one for $g$ on $e_X(x)$ according to this letter, and moves the result twice to a common output stack. By (1) the number of steps is
bounded by a polynomial in $|e_X(x)|$.

(4) Let $P_g$, $P_F$, and $P_p$ be machines that compute $g$, $F$, and $p$ in times $t_g$, $t_F$, and $t_p$, and let $n=|e_X(x)|$ and
$y_i=F^i(g(x))$. The machine runs $P_g$ and moves $y_0$ to the input stack of $P_F$. Then it repeats the following: it copies the word
$e_Y(y_i)$ on the input stack of $P_F$ and runs $P_p$ on the copy; if the answer is $1$, it moves $e_Y(y_i)$ twice to its output stack and
halts; if the answer is $0$, it runs $P_F$ and moves $e_Y(y_{i+1})$ to the input stack of $P_F$. The loop ends after the test of $y_{j(x)}$,
and every word $e_Y(y_i)$ with $i\leq j(x)$ has length at most $q(n)$. Hence there is a constant $C$ such that the number of steps is at
most

$$
t_g(n)+Cq(n)+C+\bigl(q(n)+1\bigr)\bigl(t_p(q(n))+t_F(q(n))+Cq(n)+C\bigr),
$$

which is a polynomial in $n$.

(5) A word $\langle x\rangle$ of an integer contains no bracket, and the balance of a word, the number of letters $\mathtt{[}$ minus the
number of letters $\mathtt{]}$, is $0$ for every word $\langle t\rangle$. By induction on the size, every prefix of $\langle t\rangle$ has a
balance at least $0$, and if $t$ is a sequence, every nonempty prefix other than $\langle t\rangle$ has a balance at least $1$: such a
prefix is $\mathtt{[}$ followed by a prefix of $\langle t_1\rangle\cdots\langle t_k\rangle$, and a prefix of this word is $\langle
t_1\rangle\cdots\langle t_{i-1}\rangle$ followed by a prefix of $\langle t_i\rangle$. Now let $w=\langle t\rangle$. If $w$ begins with
$\mathtt{+}$ or $\mathtt{-}$, then $t$ is the integer with this sign and with the binary digits $\mathrm{bin}(|t|)$ that follow, and
$\mathrm{bin}$ is injective. If $w$ begins with $\mathtt{[}$, then $t=(t_1,\dots,t_k)$ is a sequence and $w=\mathtt{[}\langle
t_1\rangle\cdots\langle t_k\rangle\mathtt{]}$. Here $\langle t_1\rangle$ is determined by the word $\langle t_1\rangle\cdots\langle
t_k\rangle$: it is a sign followed by the longest following word of digits if this word begins with a sign, and otherwise its shortest
nonempty prefix with balance $0$. Removing it and repeating, we see that $w$ determines $k$ and the words $\langle t_i\rangle$, which are
shorter than $w$, and by induction it determines $t$. So $t\mapsto\langle t\rangle$ is injective.

Call a word an *integer word* if it is a letter $\mathtt{+}$ followed by a word over $\{\mathtt0,\mathtt1\}$ that is empty or ends with
$\mathtt1$, or a letter $\mathtt{-}$ followed by a nonempty word over $\{\mathtt0,\mathtt1\}$ that ends with $\mathtt1$; these are exactly
the words of integers. The same description, read backwards, shows by induction on the length that a word $w\in\Sigma^*$ is a value of the
map if and only if it is an integer word, or it begins with $\mathtt{[}$, its balance is $0$, no nonempty prefix other than $w$ has the
balance $0$, every letter $\mathtt0$ or $\mathtt1$ in $w$ follows a sign or a digit, and every maximal subword of $w$ that consists of a
sign followed by digits is an integer word. Indeed, in the second case $w$ ends with $\mathtt{]}$, every nonempty proper prefix of $w$ has a
balance at least $1$, and the word between the outer brackets is a succession of maximal subwords of a sign followed by digits and of
shortest nonempty subwords with balance $0$ that begin with $\mathtt{[}$, which satisfy the same conditions. A machine checks these
conditions while it reads $w$ once from the top, with one letter on an auxiliary stack for every bracket $\mathtt{[}$ that is not yet closed
and with the last letter in its variable, in a number of steps bounded by a constant multiple of $|w|$ plus a constant.

The remaining maps are computed by machines that read their input from the top a bounded number of times, find the ends of the entries of a
sequence with the help of such an auxiliary stack for the brackets, and move letters between stacks. The map from
$\mathcal{D}\times\mathcal{D}$ removes the marks of the disjoint union and adds the outer brackets, and its inverse removes them and marks
the letters of the second entry. A datum is an integer if and only if its word begins with a sign, and $s=t$ if and only if $\langle
s\rangle=\langle t\rangle$, which is checked by comparing letters. For $t\mapsto k$ and for $(t,i)\mapsto t_i$ the machine keeps, in
addition, a natural number in binary on a further stack, with the least significant digit on top; after each entry it adds $1$ to this
number, respectively subtracts $1$ from it, which changes the digits $\mathtt1\cdots\mathtt1\mathtt0$ at the top into
$\mathtt0\cdots\mathtt0\mathtt1$, where a digit $\mathtt0$ is supplied at the end if all digits are $\mathtt1$, respectively
$\mathtt0\cdots\mathtt0\mathtt1$ into $\mathtt1\cdots\mathtt1\mathtt0$, removes a digit $\mathtt0$ at the end, and takes at most a constant
multiple of the number of digits plus a constant number of steps. As the number of entries and the number of digits are at most the size of
the input, these machines need a number of steps bounded by a polynomial in the size of the input.
:::

In the rest of the page algorithms are described by finitely many loops as in (4), whose current values are collected in a tuple, which is
again a datum, and by cases as in (3). A map that is computable in polynomial time is so on every subset of its domain, by the same machine.
By (2), (5), and {prf:ref}`prop-polynomial-time-functions`(2), an algorithm in which each loop has a number of iterations and data of sizes
bounded by polynomials in the size of the input computes a function that is computable in polynomial time; this is used without further
mention.

:::{prf:proposition} Arithmetic of integers in polynomial time
:label: prop-integer-arithmetic-polynomial-time

With the encodings of {prf:ref}`def-data-encoding`, the following maps are computable in polynomial time.

1. The maps $(x,y)\mapsto x+y$, $(x,y)\mapsto x-y$, and $(x,y)\mapsto xy$ from $\mathbb{Z}\times\mathbb{Z}$ to $\mathbb{Z}$, the map
   $\mathbb{Z}\times\mathbb{Z}\to\{0,1\}$ with the value $1$ at $(x,y)$ if and only if $x\leq y$, and the maps $x\mapsto|x|$ and
   $x\mapsto\ell(|x|)$ on $\mathbb{Z}$.
1. The map that sends $(x,y)\in\mathbb{Z}\times\mathbb{Z}$ with $y\neq0$ to the pair $(u,r)$ of integers with $x=uy+r$ and $0\leq r<|y|$.
:::

:::{prf:proof}
By {prf:ref}`lem-polynomial-time-closure` it suffices to treat natural numbers $a$ and $b$, given by the words $\mathrm{bin}(a)$ and
$\mathrm{bin}(b)$ with the least significant digit first: the sign is the first letter of the word of an integer, and the results for
integers follow by cases from those for natural numbers. For instance, for $x\geq0>y$ we have $x+y=|x|-|y|$ if $|y|\leq|x|$ and
$x+y=-(|y|-|x|)$ otherwise, and $xy=-|x||y|$. The map $x\mapsto|x|$ replaces the sign by $\mathtt{+}$, and $\ell(|x|)$ is the number of
digits, which is counted as in the proof of {prf:ref}`lem-polynomial-time-closure`(5).

To compare $a$ and $b$, a machine pops the digits of both words at the same time and remembers in its variable which of the two numbers
formed by the digits read so far is the larger, a difference in a later digit outweighing the earlier ones; if one word ends before the
other, its number is the smaller, since $\mathrm{bin}(a)$ and $\mathrm{bin}(b)$ do not end with the digit $\mathtt0$. For $a+b$ the machine
pops the digits at the same time, keeps the carry in its variable, pushes the digits of the sum on an auxiliary stack, and finally moves
them back, so that the least significant digit is again on top. For $a-b$ with $a\geq b$ it does the same with a borrow in place of the
carry and removes the digits $\mathtt0$ that stand on top of the auxiliary stack before the digits are moved back. These machines need at
most a constant multiple of $\ell(a)+\ell(b)+1$ steps.

For $ab$ we use the loop of {prf:ref}`lem-polynomial-time-closure`(4) with the triples $(u,v,w)$ of natural numbers, starting from
$(a,b,0)$, with the step

$$
(u,v,w)\mapsto\bigl(2u,\lfloor v/2\rfloor,w+u(v-2\lfloor v/2\rfloor)\bigr),
$$

and with the test $v=0$. Here $\mathrm{bin}(2u)$ arises from $\mathrm{bin}(u)$ by a digit $\mathtt0$ in front if $u\neq0$,
$\mathrm{bin}(\lfloor v/2\rfloor)$ from $\mathrm{bin}(v)$ by removing the first digit, and $v-2\lfloor v/2\rfloor$ is that digit. After $i$
steps the triple is $(2^ia,\lfloor b/2^i\rfloor,a(b-2^i\lfloor b/2^i\rfloor))$, so the loop ends after $\ell(b)$ steps with $w=ab$, and all
numbers that occur are at most $2^{\ell(b)}(a+1)\leq(2b+1)(a+1)$, so their sizes are bounded by a polynomial in the size of the input.

For the division of $a$ by $b\geq1$, let $k=\ell(a)$. The loop starts from $(k,0,a)$; while the first entry $i$ is at least $0$, it replaces
$(i,u,r)$ by $(i-1,u+2^i,r-2^ib)$ if $2^ib\leq r$ and by $(i-1,u,r)$ otherwise, where $\mathrm{bin}(2^i)$ consists of $i$ digits $\mathtt0$
and a digit $\mathtt1$. The equation $a=ub+r$ holds throughout, and so does $r<2^{i+1}b$: at the start $r=a<2^k\leq2^{k+1}b$, and a step
with $2^ib\leq r<2^{i+1}b$ gives $r-2^ib<2^ib$, while a step with $r<2^ib$ keeps $r$. So at the end, after $k+1$ steps, $0\leq r<b$, and all
numbers that occur are at most $2^{k+1}b$, whose size is bounded by a polynomial in the size of the input.

Finally let $x,y\in\mathbb{Z}$ with $y\neq0$, let $\sigma=1$ if $y>0$ and $\sigma=-1$ if $y<0$, and let $|x|=u'|y|+r'$ with $0\leq r'<|y|$.
If $x\geq0$, then $x=(\sigma u')y+r'$. If $x<0$ and $r'=0$, then $x=(-\sigma u')y$. If $x<0$ and $r'>0$, then
$x=-(u'+1)|y|+(|y|-r')=(-\sigma(u'+1))y+(|y|-r')$ with $0<|y|-r'<|y|$. This gives $(u,r)$ by cases.
:::

(sec-classes-p-and-np)=
## The classes P and NP

:::{prf:definition} The classes P and NP
:label: def-np-problem

Let $X$ be a set with an encoding $e\colon X\to A^*$ over a finite alphabet $A$. A *decision problem* on $X$ is a subset $L\subseteq X$; the
elements of $X$ are its *instances*, and those of $L$ its *positive instances*. Let $\{0,1\}$ be encoded by the words $\mathtt0$ and
$\mathtt1$ of length one.

1. $L$ belongs to the class $\mathsf{P}$ if its characteristic function $\chi_L\colon X\to\{0,1\}$ is computable in polynomial time.
1. $L$ belongs to the class $\mathsf{NP}$ if there are a finite alphabet $B$, a polynomial $q$ with coefficients in $\mathbb{N}$, and a set
   $R\subseteq X\times B^*$ that belongs to $\mathsf{P}$, where $X\times B^*$ carries the encoding $(x,w)\mapsto e(x)w$ over the disjoint
   union of $A$ and $B$ ({prf:ref}`prop-encodings-examples`), such that

   $$
     L=\{x\in X:(x,w)\in R\text{ for some }w\in B^*\}
   $$

   and every $x\in L$ has a word $w\in B^*$ with $(x,w)\in R$ and $|w|\leq q(|e(x)|)$. Then $R$ is a *verifier* for $L$, and the words $w$
   with $(x,w)\in R$ are the *certificates* for $x$.
:::

The certificates are arbitrary words over $B$, and the verifier also decides whether a word has the intended form. Often one asks instead
that $x\in L$ if and only if $x$ has a certificate of length at most $q(|e(x)|)$. A verifier in the sense of the definition is also one in
this sense, and a verifier $R$ in this sense becomes one in the sense of the definition when the pairs $(x,w)$ with $|w|>q(|e(x)|)$ are
removed from it; this does not leave $\mathsf{P}$, because a machine can count the letters of $e(x)$ and of $w$ in binary and compare $|w|$
with $q(|e(x)|)$ in polynomial time. The classes depend on the encoding, but they do not change under a change of the encoding that is
computable in polynomial time in both directions, by {prf:ref}`prop-polynomial-time-reduction-properties`(3) applied to the identity of $X$.

:::{prf:definition} Reductions in polynomial time
:label: def-polynomial-time-reduction

Let $X$ and $Y$ be sets with encodings over finite alphabets, and let $L\subseteq X$ and $M\subseteq Y$. The set $L$ is *reducible in
polynomial time* to $M$, written $L\leq_pM$, if there is a function $f\colon X\to Y$ that is computable in polynomial time such that for
every $x\in X$ we have $x\in L$ if and only if $f(x)\in M$; such an $f$ is a *reduction* of $L$ to $M$. The set $M$ is *NP-hard* if
$L\leq_pM$ for every set $X'$ with an encoding over a finite alphabet and every $L\subseteq X'$ that belongs to $\mathsf{NP}$, and it is
*NP-complete* if it is NP-hard and belongs to $\mathsf{NP}$.
:::

Compare {prf:ref}`def-many-one-reducibility`, where the function $f$ only has to be computable.

:::{prf:proposition} Properties of reductions
:label: prop-polynomial-time-reduction-properties

Let $X$, $Y$, and $Z$ be sets with encodings over finite alphabets, and let $L\subseteq X$, $M\subseteq Y$, and $N\subseteq Z$.

1. If $L$ belongs to $\mathsf{P}$, then $L$ belongs to $\mathsf{NP}$.
1. We have $L\leq_pL$, and if $L\leq_pM$ and $M\leq_pN$, then $L\leq_pN$.
1. Let $L\leq_pM$. If $M$ belongs to $\mathsf{P}$, so does $L$; if $M$ belongs to $\mathsf{NP}$, so does $L$.
1. If $L$ is NP-hard and $L\leq_pM$, then $M$ is NP-hard. If an NP-hard set belongs to $\mathsf{P}$, then every decision problem on a set
   with an encoding over a finite alphabet that belongs to $\mathsf{NP}$ belongs to $\mathsf{P}$.
:::

:::{prf:proof}
(1) Let $e$ be the encoding of $X$, take for $B$ the empty alphabet, so that $B^*=\{\varepsilon\}$, put $q=0$, and let
$R=L\times\{\varepsilon\}$. The encoding of $X\times B^*$ sends $(x,\varepsilon)$ to $e(x)$, so $\chi_R(x,\varepsilon)=\chi_L(x)$ is
computed by a machine that computes $\chi_L$. Moreover $L=\{x:(x,\varepsilon)\in R\}$, and $|\varepsilon|=0$.

(2) The identity of $X$ is a reduction of $L$ to $L$ by {prf:ref}`prop-polynomial-time-functions`(1). If $f$ is a reduction of $L$ to $M$
and $g$ one of $M$ to $N$, then $g\circ f$ is computable in polynomial time by {prf:ref}`prop-polynomial-time-functions`(2), and $x\in L$ if
and only if $g(f(x))\in N$.

(3) Let $f$ be a reduction of $L$ to $M$. If $M$ belongs to $\mathsf{P}$, then $\chi_L=\chi_M\circ f$ is computable in polynomial time by
{prf:ref}`prop-polynomial-time-functions`(2). Let $M$ belong to $\mathsf{NP}$, with $B$, $q_M$, and a verifier $R_M$ as in
{prf:ref}`def-np-problem`, and let $e_X$ and $e_Y$ be the encodings. By {prf:ref}`lem-polynomial-time-closure`(1) there is a polynomial
$q_f$ with $|e_Y(f(x))|\leq q_f(|e_X(x)|)$. Put $R_L=\{(x,w)\in X\times B^*:(f(x),w)\in R_M\}$. The map $(x,w)\mapsto(f(x),w)$ from $X\times
B^*$ to $Y\times B^*$ is computable in polynomial time by {prf:ref}`lem-polynomial-time-closure`(2) and
{prf:ref}`prop-polynomial-time-functions`(2), so $R_L$ belongs to $\mathsf{P}$. For $x\in X$ we have $x\in L$ if and only if $f(x)\in M$,
that is, if and only if $(x,w)\in R_L$ for some $w$; and if $x\in L$, there is such a $w$ with $|w|\leq q_M(|e_Y(f(x))|)\leq
q_M(q_f(|e_X(x)|))$. So $L$ belongs to $\mathsf{NP}$, with the polynomial $q_M\circ q_f$.

(4) If $L'$ belongs to $\mathsf{NP}$, then $L'\leq_pL$, and so $L'\leq_pM$ by (2). If $M$ is NP-hard and belongs to $\mathsf{P}$, then every
$L'$ in $\mathsf{NP}$ satisfies $L'\leq_pM$ and belongs to $\mathsf{P}$ by (3).
:::

:::{prf:definition} Boolean formulas and satisfiability
:label: def-boolean-formula

Let $n\geq1$. The *Boolean formulas* in the variables $x_1,\dots,x_n$ are the expressions built from the variables by the rule that with
$\varphi$ and $\psi$ also $\neg\varphi$, $(\varphi\wedge\psi)$, and $(\varphi\vee\psi)$ are formulas. The value $\varphi(a)\in\{0,1\}$ of a
formula at $a=(a_1,\dots,a_n)\in\{0,1\}^n$ is defined by $x_i(a)=a_i$, $(\neg\varphi)(a)=1-\varphi(a)$,
$(\varphi\wedge\psi)(a)=\varphi(a)\psi(a)$, and $(\varphi\vee\psi)(a)=\max(\varphi(a),\psi(a))$. If $\varphi(a)=1$, then $a$ is a
*satisfying assignment* of $\varphi$, and $\varphi$ is *satisfiable* if it has one. A *literal* is a variable or the negation of a variable;
a *clause* is a literal or a formula $(\gamma\vee\lambda)$ with a clause $\gamma$ and a literal $\lambda$; and a formula in *conjunctive
normal form* is a clause or a formula $(\varphi\wedge\gamma)$ with a formula $\varphi$ in conjunctive normal form and a clause $\gamma$.

A formula $\varphi$ with its number $n$ of variables is identified with the datum $(n,\pi(\varphi))$, where we put $\pi(x_i)=i$,
$\pi(\neg\varphi)=(-1,\pi(\varphi))$, $\pi((\varphi\wedge\psi))=(-2,\pi(\varphi),\pi(\psi))$, and
$\pi((\varphi\vee\psi))=(-3,\pi(\varphi),\pi(\psi))$. Let $\mathrm{SAT}\subseteq\Sigma^*$ be the set of the words
$\langle(n,\pi(\varphi))\rangle$ of the satisfiable formulas $\varphi$ in conjunctive normal form, and $3\mathrm{SAT}\subseteq\mathrm{SAT}$
the set of those words for which every clause of $\varphi$ has at most three literals. The *maximum satisfying assignment* of a formula
$\varphi$ in $n$ variables is

$$
\operatorname{msa}(\varphi)=\max\Bigl\{\sum_{i=1}^na_i2^{n-i}:a\in\{0,1\}^n,\ \varphi(a)=1\Bigr\}\in\mathbb{N}
$$

if $\varphi$ is satisfiable, and $\operatorname{msa}(\varphi)=0$ otherwise.
:::

The map $\pi$ is injective, since the datum $\pi(\varphi)$ is a positive integer for a variable and a sequence with the first entry $-1$,
$-2$, or $-3$ otherwise. If $\varphi$ is satisfiable, the binary digits of $\operatorname{msa}(\varphi)$, the most significant one first and
filled up with digits $0$ to $n$ digits, are $a_1,\dots,a_n$ for the satisfying assignment $a$ that comes last in the lexicographic order.

:::{prf:theorem} Cook–Levin theorem
:label: thm-cook-levin

As decision problems on $\Sigma^*$, with the identity of $\Sigma^*$ as encoding, the sets $\mathrm{SAT}$ and $3\mathrm{SAT}$ are
NP-complete.
:::

The theorem is given here without proof. It is usually stated for languages over $\{0,1\}$ and for Turing machines, without fixing an
encoding of the formulas in detail; {prf:ref}`prop-polynomial-time-functions`(3) relates Turing machines to the stack machines used here. It
is also enough to consider sets of words. Let $L\subseteq X$ belong to $\mathsf{NP}$ with a verifier $R$ and a polynomial $q$ as in
{prf:ref}`def-np-problem`, let $e\colon X\to A^*$ be the encoding, and let a machine compute $\chi_R$ in polynomial time $t$. The words
$v\in A^*$ for which there is a word $w$ with $|w|\leq q(|v|)$ such that the machine, started with the word $vw$, gives the answer $1$ after
at most $t(|v|+|w|)$ steps form a set in $\mathsf{NP}$, and $e(x)$ belongs to it if and only if $x\in L$; so $e$ is a reduction of $L$ to
this set. The letters of $A$ can be replaced by words over $\{0,1\}$ of a fixed length. That the two sets belong to $\mathsf{NP}$ is the
easy part: a certificate for $\langle(n,\pi(\varphi))\rangle$ lists the indices of the variables that occur in $\varphi$ together with their
values in a satisfying assignment. The values of the other variables do not matter, and their number can be large compared with the size of
the datum, since $n$ is written in binary.

:::{prf:definition} The $3$-colouring problem
:label: def-three-colouring-problem

Let $\mathcal{G}$ be the set of the finite graphs $G$ with $V(G)=\{1,\dots,n\}$ for some $n\in\mathbb{N}$, with the encoding of
{prf:ref}`def-data-encoding`. The *$3$-colouring problem* is the decision problem on $\mathcal{G}$ whose positive instances are the
$3$-colourable graphs. The clique number of {prf:ref}`def-graph-clique` is regarded as a function $\omega\colon\mathcal{G}\to \mathbb{N}$.
:::

Every finite graph is isomorphic to a graph in $\mathcal{G}$.

:::{prf:theorem} NP-completeness of $3$-colourability
:label: thm-three-colouring-complete

The set of the $3$-colourable graphs in $\mathcal{G}$ is NP-complete.
:::

The theorem is given here without proof. From a formula in conjunctive normal form whose clauses have at most three literals one constructs,
in polynomial time, a graph that is $3$-colourable if and only if the formula is satisfiable; only the variables that occur in the formula
give vertices of the graph. With {prf:ref}`thm-cook-levin` and {prf:ref}`prop-polynomial-time-reduction-properties`(4) this gives the
NP-hardness. That the set belongs to $\mathsf{NP}$ is the easy part: a word $c_1\cdots c_n$ over $\{1,2,3\}$ is a certificate for $G$ if it
has the length $n=|V(G)|$ and $c_i\neq c_j$ whenever $ij$ is an edge, and these $n^2$ conditions are checked in polynomial time by
{prf:ref}`lem-polynomial-time-closure`.

(sec-oracles-and-optimisation)=
## Oracles and optimisation problems

:::{prf:definition} Machines with an oracle and the classes $\mathsf{FP}^{\mathsf{NP}}$
:label: def-oracle-classes

An *oracle machine* is a stack machine $P=(K,(\Gamma_k)_{k\in K},\Lambda,\ell_0,V,v_0,(P_\ell)_{\ell\in\Lambda})$ as in
{prf:ref}`def-stack-machine` with a distinguished stack $\kappa\in K$, the *query stack*, in whose statements a further command
$\mathrm{query}_g$ with $g\colon V\times\{0,1\}\to V$ may occur. Let $O\subseteq\Gamma_\kappa^*$, the *oracle*. The execution with respect
to $O$ is defined as in {prf:ref}`def-stack-machine`, with

$$
(\mathrm{query}_g\cdot s)[v,S]=s[g(v,\chi_O(S_\kappa)),S'],
$$

where $S'_\kappa=\varepsilon$ and $S'_k=S_k$ for $k\neq\kappa$. So the machine asks whether the word on its query stack belongs to $O$,
receives the answer in its variable, and finds its query stack empty. Steps, and the computation of a function between encoded sets in time
$t$, are defined as in {prf:ref}`def-stack-machine` and {prf:ref}`def-polynomial-time-computable`, with respect to $O$, and a computation
uses at most $z$ *queries* if at most $z$ commands $\mathrm{query}_g$ are executed in it. Let $X$ and $Y$ be sets with encodings $e_X$ and
$e_Y$ over finite alphabets, let $f\colon X\to Y$, and let $z\colon\mathbb{N}\to\mathbb{N}$.

1. Let $C$ be a finite alphabet and $O\subseteq C^*$. Then $f$ belongs to $\mathsf{FP}^O$ if it is computable in polynomial time by an
   oracle machine with $\Gamma_\kappa=C$ with respect to $O$, and to $\mathsf{FP}^{O[z]}$ if there is such a machine whose computation on
   every $x\in X$ uses at most $z(|e_X(x)|)$ queries.
1. $f$ belongs to $\mathsf{FP}^{\mathsf{NP}}$, respectively to $\mathsf{FP}^{\mathsf{NP}[z]}$, if it belongs to $\mathsf{FP}^O$,
   respectively to $\mathsf{FP}^{O[z]}$, for a finite alphabet $C$ and a set $O\subseteq C^*$ that belongs to $\mathsf{NP}$ as a decision
   problem on $C^*$ with the identity of $C^*$ as encoding. It belongs to $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$ if it belongs to
   $\mathsf{FP}^{\mathsf{NP}[z]}$ for $z(n)=\lfloor c\log_2(n+2)\rfloor$ with some $c\in\mathbb{N}$.
:::

:::{prf:proposition} Satisfiability as the oracle
:label: prop-oracle-satisfiability

Let $X$ and $Y$ be encoded sets, let $f\colon X\to Y$, and let $z\colon\mathbb{N}\to\mathbb{N}$. Then $f$ belongs to
$\mathsf{FP}^{\mathsf{NP}[z]}$ if and only if it belongs to $\mathsf{FP}^{\mathrm{SAT}[z]}$, and it belongs to $\mathsf{FP}^{\mathsf{NP}}$
if and only if it belongs to $\mathsf{FP}^{\mathrm{SAT}}$.
:::

:::{prf:proof}
The set $\mathrm{SAT}\subseteq\Sigma^*$ belongs to $\mathsf{NP}$ by {prf:ref}`thm-cook-levin`, which gives one direction of both claims.
Conversely, let $M$ be an oracle machine that computes $f$ in time $t$, a polynomial, with respect to an oracle $O\subseteq C^*$ in
$\mathsf{NP}$, and let $c$ be the largest number of commands in a statement of $M$. By {prf:ref}`thm-cook-levin` there is a reduction
$r\colon C^*\to\Sigma^*$ of $O$ to $\mathrm{SAT}$; let $P_r$ compute it in time $t_r$, a polynomial, with an input stack $i_r$ and an output
stack $o_r\neq i_r$, which can be arranged by moving the output to a new stack at the end. As in the proof of
{prf:ref}`prop-polynomial-time-functions`(2), let $M'$ have the stacks of $M$ and of $P_r$, with the query stack $\kappa$ of $M$ identified
with $i_r$, and the query stack $o_r$; its variable takes values in the product of the sets of values of $M$ and of $P_r$ and of the finite
set of places of commands $\mathrm{query}_g$ in the statements of $M$. Every part $\mathrm{query}_g\cdot s$ of a statement of $M$ is
replaced by a jump to the initial label of $P_r$ that records the place in the variable; when $P_r$ halts, $M'$ jumps to a new label whose
statement removes this record and continues with $\mathrm{query}_g\cdot s$, now with respect to the query stack $o_r$ and the oracle
$\mathrm{SAT}$. Since $P_r$ leaves $i_r$ empty, $o_r$ holds $r(w)$ for the word $w$ that $M$ would ask about, and
$\chi_{\mathrm{SAT}}(r(w))=\chi_O(w)$, the machine $M'$ computes $f$ with the same number of queries. On an input of length $n$ the machine
$M$ makes at most $t(n)$ steps, in each of which it executes at most $c$ commands. So its stacks receive at most $ct(n)$ letters, every word
$w$ that it asks about has length at most $n+ct(n)$, and it asks at most $ct(n)$ queries. Hence $M'$ needs at most

$$
t(n)+ct(n)\bigl(t_r(n+ct(n))+2\bigr)
$$

steps, a polynomial in $n$.
:::

:::{prf:definition} Metric reductions
:label: def-metric-reduction

Let $X$ and $Y$ be encoded sets, let $\mathbb{N}$ carry the encoding of {prf:ref}`def-data-encoding` and $X\times\mathbb{N}$ the encoding of
{prf:ref}`prop-encodings-examples`(2), and let $f\colon X\to\mathbb{N}$ and $g\colon Y\to\mathbb{N}$. A *metric reduction* of $f$ to $g$ is
a pair $(k,h)$ of maps $k\colon X\to Y$ and $h\colon X\times\mathbb{N}\to\mathbb{N}$ that are computable in polynomial time such that
$f(x)=h(x,g(k(x)))$ for every $x\in X$. Let $\mathcal{C}$ be $\mathsf{FP}^{\mathsf{NP}}$ or $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$. The
function $g$ is *hard* for $\mathcal{C}$ under metric reductions if for every finite alphabet $C$ every function $f\colon C^*\to\mathbb{N}$
that belongs to $\mathcal{C}$, with the identity of $C^*$ as encoding, has a metric reduction to $g$, and $g$ is *complete* for
$\mathcal{C}$ under metric reductions if moreover $g$ belongs to $\mathcal{C}$.
:::

A reduction $f$ of $L$ to $M$ as in {prf:ref}`def-polynomial-time-reduction` gives the metric reduction $(f,h)$ of $\chi_L$ to $\chi_M$ with
$h(x,m)=m$.

:::{prf:proposition} Composition of metric reductions
:label: prop-metric-reduction-composition

Let $X$, $Y$, and $Z$ be encoded sets, and let $f\colon X\to\mathbb{N}$, $g\colon Y\to\mathbb{N}$, and $g'\colon Z\to\mathbb{N}$. If $f$ has
a metric reduction to $g$ and $g$ has one to $g'$, then $f$ has one to $g'$. If $g$ is hard for $\mathsf{FP}^{\mathsf{NP}}$, or for
$\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$, and has a metric reduction to $g'$, then $g'$ is hard for this class.
:::

:::{prf:proof}
Let $(k_1,h_1)$ be a metric reduction of $f$ to $g$ and $(k_2,h_2)$ one of $g$ to $g'$. Put $k=k_2\circ k_1$ and
$h(x,m)=h_1(x,h_2(k_1(x),m))$. Then

$$
f(x)=h_1(x,g(k_1(x)))=h_1\bigl(x,h_2(k_1(x),g'(k_2(k_1(x))))\bigr)=h(x,g'(k(x))).
$$

The map $k$ is computable in polynomial time by {prf:ref}`prop-polynomial-time-functions`(2), and so is $h$, since $(x,m)\mapsto (k_1(x),m)$
and $(x,m)\mapsto(x,h_2(k_1(x),m))$ are computable in polynomial time by {prf:ref}`lem-polynomial-time-closure`(2) and
{prf:ref}`prop-polynomial-time-functions`(2). The second claim follows, since every function to which the definition of hardness refers has
a metric reduction to $g$.
:::

:::{prf:theorem} Completeness of the maximum satisfying assignment and of the clique number
:label: thm-krentel-complete

Let $\mathcal{F}$ be the set of the Boolean formulas $\varphi$ with their numbers $n$ of variables such that each of the variables
$x_1,\dots,x_n$ occurs in $\varphi$, with the encoding of {prf:ref}`def-boolean-formula`.

1. The function $\operatorname{msa}\colon\mathcal{F}\to\mathbb{N}$ is complete for $\mathsf{FP}^{\mathsf{NP}}$ under metric reductions.
1. The clique number $\omega\colon\mathcal{G}\to\mathbb{N}$ is complete for $\mathsf{FP}^{\mathsf{NP}[O(\log n)]}$ under metric reductions.
:::

The theorem is given here without proof. The condition that every variable occurs in $\varphi$ bounds $n$, and with it the number of binary
digits of $\operatorname{msa}(\varphi)$, by the size of $\varphi$. It cannot be left out: the formula $x_1$, regarded as a formula in $n$
variables, has the maximum satisfying assignment $2^n-1$ with $n$ digits, while the size of its datum is $\ell(n)+5$. The hardness is not
affected by the condition: the formulas constructed in its proof from a word $x$ have a number of variables bounded by a polynomial in
$|x|$, and $(\varphi\wedge(x_i\vee\neg x_i))$ has the same satisfying assignments as $\varphi$.

The hardness is obtained from the class $\mathrm{OptP}$ of the functions whose value at a word $x$ is the largest of the binary numbers that
a nondeterministic Turing machine working in polynomial time writes on its branches, and from the subclasses $\mathrm{OptP}[z(n)]$ of those
functions whose values have at most $z(n)$ binary digits on inputs of length $n$. Under metric reductions $\operatorname{msa}$ is complete
for $\mathrm{OptP}$ and $\omega$ for $\mathrm{OptP}[O(\log n)]$; and, for bounds $z$ that are monotone and computable in polynomial time in
a suitable sense, every function in $\mathsf{FP}^{\mathrm{SAT}[z]}$ has the form $x\mapsto h(x,g(x))$ with $g$ in $\mathrm{OptP}[z(n)]$ and
$h$ computable in polynomial time. That satisfiability serves as the oracle here makes no difference, by
{prf:ref}`prop-oracle-satisfiability`.

Membership in the classes is the easy part: $\operatorname{msa}(\varphi)$ is found by asking first whether $\varphi$ is satisfiable and
then, for $i=1,\dots,n$ in turn, whether $\varphi$ has a satisfying assignment that begins with the digits $a_1,\dots,a_{i-1}$ found so far
and with $a_i=1$; and $\omega(G)$ is found by a binary search with questions of the form whether $G$ has a clique with at least $m$
elements.

(sec-arithmetic-in-polynomial-time)=
## Arithmetic in polynomial time

:::{prf:proposition} Number theory and linear algebra in polynomial time
:label: prop-modular-polynomial-time

With the encodings of {prf:ref}`def-data-encoding`, there are functions that are computable in polynomial time and that assign

1. to $(a,b)\in\mathbb{Z}\times\mathbb{Z}$ a triple $(g,x,y)$ of integers with $g=\gcd(a,b)=ax+by$;
1. to $(a,n)\in\mathbb{Z}\times\mathbb{Z}$ with $n\geq1$ the integer $a\bmod n\in\{0,\dots,n-1\}$ that is congruent to $a$ modulo $n$, and,
   if $a$ and $n$ are coprime, the integer $x\in\{0,\dots,n-1\}$ with $ax\equiv1\pmod n$;
1. to $(a,e,n)\in\mathbb{Z}^3$ with $e\geq0$ and $n\geq1$ the integer $a^e\bmod n$;
1. to a sequence $((n_1,a_1),\dots,(n_k,a_k))$ of pairs of integers with $n_i\geq1$ for all $i$ and $\gcd(n_i,n_j)=1$ for $i\neq j$ the
   integer $x\in\{0,\dots,n_1\cdots n_k-1\}$ with $x\equiv a_i\pmod{n_i}$ for all $i$;
1. to a pair of rational numbers their sum, their difference, their product, their quotient if the second one is not $0$, and the value $1$
   or $0$ according as the first one is at most the second one or not;
1. to a matrix $A\in M_{m,n}(\mathbb{Q})$ its rank, to a matrix $A\in M_n(\mathbb{Q})$ its determinant, and to a pair $(A,p)$ of a matrix
   $A\in M_{m,n}(\mathbb{Z})$ and a prime number $p$ the rank over $\mathbb{Z}/p\mathbb{Z}$ of the matrix of the classes of the entries of
   $A$ and, if $m=n$, the integer $\det A\bmod p$;
1. to a pair $(A,b)$ with $A\in M_{m,n}(\mathbb{Q})$, $m\geq1$, and $b\in\mathbb{Q}^m$ a vector $x\in\mathbb{Q}^n$ with $Ax=b$ if there is
   one, and the integer $0$ otherwise;
1. to a pair $(A,b)$ with $A\in M_{m,n}(\mathbb{Z})$, $m\geq1$, and $b\in\mathbb{Z}^m$ a pair $(x,W)$, in which $W\in
   M_{n,n-r}(\mathbb{Z})$, with $r=\operatorname{rank}A$, is a matrix whose columns form a basis of the group $\{u\in\mathbb{Z}^n:Au=0\}$,
   and $x$ is a vector of $\mathbb{Z}^n$ with $Ax=b$ if there is one and the integer $0$ otherwise.
:::

:::{prf:proof}
All algorithms below are loops whose numbers of iterations and whose data have sizes bounded by polynomials in the size of the input, and
all their steps are arithmetic operations of {prf:ref}`prop-integer-arithmetic-polynomial-time`; so they compute functions that are
computable in polynomial time by {prf:ref}`lem-polynomial-time-closure`.

(1) If $b=0$, take $(g,x,y)=(|a|,\sigma,0)$ with $\sigma=1$ if $a\geq0$ and $\sigma=-1$ otherwise. If $b<0$, compute a triple for $(a,-b)$
and replace $y$ by $-y$. Let $b\geq1$. Put $r_0=b$, $s_0=0$, $r_1=a\bmod b$, and $s_1=1$, and as long as $r_i\neq0$ let $r_{i+1}$ be the
remainder of $r_{i-1}$ upon division by $r_i$, with quotient $u_i$, and $s_{i+1}=(s_{i-1}-u_is_i)\bmod b$. Then $r_i\equiv as_i\pmod b$ for
all $i$, by induction, since $r_{i+1}=r_{i-1}-u_ir_i$. Every common divisor of $r_{i-1}$ and $r_i$ divides $r_{i+1}$, and every common
divisor of $r_i$ and $r_{i+1}$ divides $r_{i-1}$, so $\gcd(r_i,r_{i+1})=\gcd(r_{i-1},r_i)=\gcd(b,a\bmod b)=\gcd(a,b)$ by
{prf:ref}`thm-bezout-identity`. Let $k$ be the index with $r_k\neq0$ and $r_{k+1}=0$. Then $g=r_k=\gcd(r_k,0)=\gcd(a,b)$, and with $x=s_k$
the integer $y=(g-ax)/b$ exists because $g\equiv as_k\pmod b$. If $r_i\leq r_{i-1}/2$, then $r_{i+1}<r_i\leq r_{i-1}/2$, and otherwise
$u_i=1$ and $r_{i+1}=r_{i-1}-r_i<r_{i-1}/2$; so $r_{2i}<b/2^i$ for every $i\geq1$ for which $r_{2i}$ is defined, and as $b<2^{\ell(b)}$ we
get $k<2\ell(b)$. All numbers that occur have absolute value at most $(|a|+b+1)b$.

(2) The integer $a\bmod n$ is the remainder of {prf:ref}`prop-integer-arithmetic-polynomial-time`(2). If $a$ and $n$ are coprime, (1) gives
$ax'+ny'=1$, and $x=x'\bmod n$ satisfies $ax\equiv1\pmod n$.

(3) The loop works with triples $(c,e',v)$, starting from $(a\bmod n,e,1\bmod n)$, and replaces $(c,e',v)$ by $(c^2\bmod n,\lfloor
e'/2\rfloor,v\bmod n)$ if $e'$ is even and by $(c^2\bmod n,\lfloor e'/2\rfloor,vc\bmod n)$ if $e'$ is odd, until $e'=0$. After $i$ steps
$c\equiv a^{2^i}$ and $v\,c^{e'}\equiv a^e\pmod n$, so after $\ell(e)$ steps $v=a^e\bmod n$. All numbers that occur are smaller than $n^2$
or are at most $e$.

(4) If $k=0$, the output is $0$. Otherwise put $x_1=a_1\bmod n_1$ and $N_1=n_1$, and for $j<k$ let $w_j$ be the inverse of $N_j$ modulo
$n_{j+1}$ from (2), which exists because $N_j=n_1\cdots n_j$ and $n_{j+1}$ are coprime by {prf:ref}`prop-coprime-divisibility`(4), and put

$$
x_{j+1}=x_j+N_j\bigl((a_{j+1}-x_j)w_j\bmod n_{j+1}\bigr),\qquad N_{j+1}=N_jn_{j+1}.
$$

By induction $0\leq x_j<N_j$ and $x_j\equiv a_i\pmod{n_i}$ for $i\leq j$: modulo $N_j$ the new term is $0$, and modulo $n_{j+1}$ we have
$x_{j+1}\equiv x_j+(a_{j+1}-x_j)=a_{j+1}$; moreover $x_{j+1}\leq N_j-1+N_j(n_{j+1}-1)<N_{j+1}$. So $x=x_k$, which is unique by
{prf:ref}`thm-chinese-remainder-integers`. The size of $N_k$ is at most the sum of the sizes of the $n_i$.

(5) For $a/b$ and $c/d$ in lowest terms with $b,d\geq1$, the sum is the fraction $(ad+bc)/(bd)$, the difference and the product are
analogous, and the quotient is $(ad)/(bc)$ if $c\neq0$; each fraction $u/v$ with $v\neq0$ is brought into lowest terms with a positive
denominator by dividing $u$ and $v$ by $\pm\gcd(u,v)$, computed by (1). Finally $a/b\leq c/d$ if and only if $ad\leq bc$.

(6) If $m=0$ or $n=0$, all ranks are $0$, and the determinant of the matrix with no rows and no columns is $1$. So let $m,n\geq1$; then $m$
and $n$ are at most the number of entries of $A$. We begin with ranks and determinants over $\mathbb{Z}/p\mathbb{Z}$, which is a field by
{prf:ref}`prop-units-modulo-n`(2). Let $A\in M_{m,n}(\mathbb{Z})$ have entries in $\{0,\dots,p-1\}$, after the reduction of (2). The loop
runs over the columns $j=1,\dots,n$ with a current row $i$, starting with $i=1$: if some row $i'\geq i$ has an entry not divisible by $p$ in
column $j$, the rows $i$ and $i'$ are exchanged if $i'\neq i$, for each row $i''>i$ the row $i$ multiplied by $a_{i''j}a_{ij}^{-1}$ is
subtracted from the row $i''$, with the inverse from (2) and all entries reduced modulo $p$, and $i$ is replaced by $i+1$. The result $B$ is
in row echelon form ({prf:ref}`def-row-echelon-form`), and $B=QA$ over $\mathbb{Z}/p\mathbb{Z}$ with a product $Q$ of elementary matrices,
which is invertible ({prf:ref}`prop-elementary-row-operations`); so $A$ is row equivalent to $B$, and the number of nonzero rows of $B$ is
the rank of $A$ over $\mathbb{Z}/p\mathbb{Z}$ by {prf:ref}`prop-pivots-and-rank`. If $m=n$, then $B$ is upper triangular, since the pivot of
its row $i$ lies in a column $j_i\geq i$; every exchange changes the sign of the determinant and every subtraction does not change it, so
$\det A$ is congruent to $(-1)^e$ times the product of the diagonal entries of $B$ modulo $p$, where $e$ is the number of exchanges
({prf:ref}`prop-determinant-rules`(1) and (4)). There are at most $mn$ row operations on rows of $n$ numbers smaller than $p$.

Now let $A\in M_{m,n}(\mathbb{Q})$. Multiplying every row $i$ by the product $d_i\geq1$ of the denominators of its entries gives a matrix
$A'\in M_{m,n}(\mathbb{Z})$. Each minor of $A'$ is the corresponding minor of $A$ times the product of the $d_i$ of its rows
({prf:ref}`prop-determinant-rules`(1)), so the same minors are not $0$, and $A'$ and $A$ have the same rank by
{prf:ref}`prop-rank-and-minors`; if $m=n$, then $\det A'=d_1\cdots d_n\det A$. Let $M\geq1$ be the largest of $1$ and the absolute values of
the entries of $A'$, and put $K=n(\ell(n)+\ell(M))+1$, which is bounded by a polynomial in the size of the input. Every $r\times r$
submatrix of $A'$ with $r\leq n$ has columns of euclidean norm at most $\sqrt rM$, so its determinant $\Delta$ satisfies

$$
|\Delta|\leq(\sqrt rM)^r\leq(nM)^n<2^{n\ell(n)}2^{n\ell(M)}<2^K
$$

by {prf:ref}`thm-hadamard-determinant-inequality`(2). For a prime number $p$ the determinant of the reduction modulo $p$ of a square matrix
is the class of its determinant ({prf:ref}`prop-determinant-rules`(2)). So by {prf:ref}`prop-rank-and-minors`, applied over
$\mathbb{Z}/p\mathbb{Z}$ and over $\mathbb{Q}$, the rank $r_p$ of $A'$ over $\mathbb{Z}/p\mathbb{Z}$ is at most the rank $r$ of $A'$.
Conversely let $\Delta$ be a nonzero $r$-minor of $A'$. By {prf:ref}`cor-prime-avoiding-integer`(2), with $k=K$ and $L=0$, there is a prime
number $p\leq(K+1)^2$ that does not divide $\Delta$, and then $r_p\geq r$. Hence $r$ is the largest of the ranks $r_p$ over the prime
numbers $p\leq(K+1)^2$. These primes are found by testing, for each $q\leq(K+1)^2$, whether some $d$ with $2\leq d<q$ divides $q$
({prf:ref}`def-prime-number`), which takes a number of divisions bounded by a polynomial in $K$.

For the determinant of $A'\in M_n(\mathbb{Z})$, $n\geq1$, let $p_1<\dots<p_{K+1}$ be the first $K+1$ prime numbers; they are at most
$(K+1)^2$ by {prf:ref}`cor-kth-prime-bound`, since $K+1\geq2$. Their product $P$ is at least $2^{K+1}>2|\det A'|$. The residues of $\det A'$
modulo the $p_i$ and (4) give the integer $D\in\{0,\dots,P-1\}$ with $D\equiv\det A'\pmod P$, by {prf:ref}`thm-chinese-remainder-integers`.
As $\det A'$ is the only integer $y$ with $y\equiv D\pmod P$ and $2|y|<P$, we get $\det A'=D$ if $2D<P$ and $\det A'=D-P$ otherwise. Then
$\det A=\det A'/(d_1\cdots d_n)$, by (5).

(7) As $m\geq1$, the number $n$ of entries of $x$ is at most the number of entries of $A$. Multiply each row of the matrix $(A\;b)$ by the
product of the denominators of its entries; this gives a system $A'x=b'$ with integral entries and the same solutions. Let
$r=\operatorname{rank}A'$. If $\operatorname{rank}(A'\;b')\neq r$, then $b'$ is not in the column space of $A'$, and the output is $0$. If
$\operatorname{rank}(A'\;b')=r=0$, then $A'=0$ and $b'=0$, and the output is $x=0$. Otherwise choose rows greedily: for $i=1,\dots,m$ add
$i$ to the set $I$, empty at first, if the rows of $A'$ with numbers in $I\cup\{i\}$ form a matrix of rank $|I|+1$. At the end the rows of
$A'$ with numbers in $I$ are linearly independent and every other row is a linear combination of them, so $|I|=r$. The rows of $(A'\;b')$
with numbers in $I$ are linearly independent too, since their parts in $A'$ are, and as there are $r=\operatorname{rank}(A'\;b')$ of them,
every row of $(A'\;b')$ is a linear combination of them. In the same way choose a set $J$ of $r$ columns of the matrix $A'_I$ of these rows
such that the matrix $B=A'_{I,J}\in M_r(\mathbb{Z})$ has rank $r$, so that $\det B\neq0$. By {prf:ref}`thm-cramers-rule`(3) the vector
$y\in\mathbb{Q}^r$ with $y_j=\det B_j(b'_I)/\det B$, where $B_j(b'_I)$ is $B$ with the column $j$ replaced by $b'_I$, satisfies $By=b'_I$.
Let $x$ have the entries of $y$ in the places $J$ and $0$ elsewhere. Then $A'_Ix=b'_I$, and every row $(a'_i\;b'_i)$ of $(A'\;b')$ is a
combination $\sum_{i'\in I}c_{i'}(a'_{i'}\;b'_{i'})$, so $a'_ix=\sum c_{i'}b'_{i'}=b'_i$. The determinants are computed by (6), and the rank
tests of the greedy choices by (6).

(8) Again $n$ is at most the number of entries of $A$. Compute $r$ and, if $r\geq1$, the set $I$ as in (7). If $r=0$, then $A=0$, the
columns of the identity matrix of size $n$ form the basis $W$, and $x=0$ is a solution if $b=0$, while there is none otherwise. Let
$r\geq1$. As in (7), every row of $A$ is a linear combination of the rows with numbers in $I$, so $Au=0$ if and only if $A_Iu=0$; and if
$\operatorname{rank}(A\;b)=r$, then $Au=b$ if and only if $A_Iu=b_I$, while for $\operatorname{rank}(A\;b)\neq r$ there is no solution in
$\mathbb{Q}^n$, hence none in $\mathbb{Z}^n$. The matrix $A_I\in M_{r,n}(\mathbb{Z})$ has rank $r$. The encoding of
{prf:ref}`thm-kannan-bachem` writes the same integers in the same order as {prf:ref}`def-data-encoding`, up to the order of the binary
digits and of the entries, which it leaves open, and up to the separating letters and the brackets; its words and the words of this page are
translated into each other in polynomial time, by reversing words of digits, by computing the numbers of entries from the numbers of rows
and columns, and by moving entries ({prf:ref}`lem-polynomial-time-closure`). So the function of {prf:ref}`thm-kannan-bachem`(1) is
computable in polynomial time also with respect to the encodings of this page. It gives $U\in M_n(\mathbb{Z})$ with $\det U=\pm1$ and a
lower triangular $T\in M_r(\mathbb{Z})$ with positive diagonal entries such that $A_IU=(T\;0)$. As $U$ is invertible over $\mathbb{Z}$,
every $u\in\mathbb{Z}^n$ is $u=Uv$ with $v\in\mathbb{Z}^n$, and $A_Iu=Tv'$ for the vector $v'$ of the first $r$ entries of $v$. Since $T$ is
invertible over $\mathbb{Q}$, $A_Iu=0$ holds if and only if $v'=0$; so the last $n-r$ columns of $U$, which are linearly independent, form a
basis $W$ of the group of the integral solutions of $Au=0$. If $\operatorname{rank}(A\;b)\neq r$, the output is $(0,W)$ with the integer $0$
in place of $x$. Otherwise $A_Iu=b_I$ has an integral solution if and only if the solution $y\in\mathbb{Q}^r$ of $Ty=b_I$ is integral, and
then $x=U(y,0)$ is one, with $n-r$ entries $0$. The vector $y$ is computed by forward substitution, $y_i=(b_i-\sum_{j<i}T_{ij}y_j)/T_{ii}$
for the rows $b_i$ of $b_I$; the loop stops with the output $0$ as soon as the division leaves a remainder. As long as it does not stop, the
$y_j$ found are integers, and by {prf:ref}`thm-cramers-rule`(3) and {prf:ref}`thm-hadamard-determinant-inequality`(2) they satisfy
$|y_j|\leq(\sqrt rM_1)^r$, where $M_1\geq1$ bounds the absolute values of the entries of $T$ and $b_I$, since $\det T\geq1$. By
{prf:ref}`lem-polynomial-time-closure`(1) the size of $T$, and so $\ell(M_1)$, is bounded by a polynomial in the size of the input, and so
are the sizes of all numbers that occur.
:::

:::{prf:proposition} Pratt certificates
:label: prop-primality-certificates

A *Pratt certificate* is a finite sequence $\Lambda=(E_1,\dots,E_k)$ whose entries are finite sequences of integers

$$
E_i=(q_i,a_i,r_{i,1},\dots,r_{i,j_i}),\qquad j_i\geq0,
$$

such that, with $Q=\{q_1,\dots,q_k\}$, the following holds for every $i$: $q_i\geq2$, $r_{i,l}\in Q$ for $l=1,\dots,j_i$,
$q_i-1=r_{i,1}r_{i,2}\cdots r_{i,j_i}$, $a_i^{q_i-1}\equiv1\pmod{q_i}$, and $a_i^{(q_i-1)/r_{i,l}}\not\equiv1\pmod{q_i}$ for
$l=1,\dots,j_i$. The certificate *certifies* the elements of $Q$.

1. An integer $n\geq2$ is a prime number if and only if there is an integer $a$ with $a^{n-1}\equiv1\pmod n$ and
   $a^{(n-1)/q}\not\equiv1\pmod n$ for every prime number $q$ that divides $n-1$.
1. Every integer that a Pratt certificate certifies is a prime number. Every prime number $p$ is certified by a Pratt certificate $\Lambda$
   with at most $2\log_2p-1$ entries $E_i$, whose integers lie in $\{1,\dots,p\}$, and with $|\langle\Lambda\rangle|\leq 10|\langle
   p\rangle|^2$.
1. The set of the pairs $(n,w)\in\mathbb{Z}\times\Sigma^*$ such that $w=\langle\Lambda\rangle$ for a Pratt certificate $\Lambda$ that
   certifies $n$ belongs to $\mathsf{P}$, with the encoding $(n,w)\mapsto\langle n\rangle w$ over the disjoint union of $\Sigma$ with
   itself. So the set of the prime numbers belongs to $\mathsf{NP}$ as a decision problem on $\mathbb{Z}$ with the encoding of
   {prf:ref}`def-data-encoding`.
1. The set of the finite sequences all of whose entries are prime numbers belongs to $\mathsf{NP}$ as a decision problem on the set of all
   finite sequences of integers with the encoding of {prf:ref}`def-data-encoding`.
:::

:::{prf:proof}
(1) Let $a$ be as in the statement. Since $a\cdot a^{n-2}\equiv1\pmod n$, the integer $a$ is coprime to $n$
({prf:ref}`prop-units-modulo-n`(1)); let $t$ be its order modulo $n$ ({prf:ref}`def-multiplicative-order`). By
{prf:ref}`prop-order-properties`(1), $t$ divides $n-1$. If $t<n-1$, let $q$ be a prime number that divides $\frac{n-1}t$
({prf:ref}`thm-fundamental-theorem-arithmetic`); then $t$ divides $\frac{n-1}q$, and $a^{(n-1)/q}\equiv1\pmod n$ by
{prf:ref}`prop-order-properties`(1), a contradiction. So $t=n-1$, and since $t$ divides $\varphi(n)$ ({prf:ref}`prop-order-properties`(1)),
we get $\varphi(n)\geq n-1$. The integer $n$ is not coprime to $n$, so $\varphi(n)=n-1$ ({prf:ref}`def-euler-totient`), and every integer
$d$ with $1<d<n$ is coprime to $n$ and does not divide $n$. Hence $n$ is a prime number. Conversely, let $n$ be a prime number, and let $a$
be a primitive root modulo $n$ ({prf:ref}`thm-primitive-roots-prime`). Its order is $\varphi(n)=n-1$ ({prf:ref}`prop-totient-values`(3)), so
$a^{n-1}\equiv1\pmod n$, and for a prime number $q$ dividing $n-1$ we have $1\leq\frac{n-1}q<n-1$ and therefore $a^{(n-1)/q}\not\equiv1\pmod
n$.

(2) Let $\Lambda$ be a Pratt certificate, and suppose that some element of $Q$ is not a prime number. Let $q$ be the smallest such element,
$q=q_i$. The integers $r_{i,l}$ belong to $Q$, so they are at least $2$, and their product is $q-1$; so each of them is at most $q-1$ and is
a prime number by the choice of $q$. By {prf:ref}`thm-euclid-lemma`(1) every prime number that divides $q-1$ divides some $r_{i,l}$, and so
is equal to it. So $a_i^{(q-1)/s}\not\equiv1\pmod q$ for every prime number $s$ dividing $q-1$, and $a_i^{q-1}\equiv1\pmod q$; by (1) the
integer $q\geq2$ is a prime number, a contradiction.

For a prime number $p$ we define a certificate $\Lambda(p)$ by induction. Let $\Lambda(2)=((2,1))$; it is a Pratt certificate, since $2-1$
is the empty product and $1^1\equiv1\pmod2$. Let $p\geq3$, write $p-1=r_1\cdots r_j$ as a product of prime numbers, $j\geq1$
({prf:ref}`thm-fundamental-theorem-arithmetic`), let $s_1,\dots,s_u$ be the distinct prime divisors of $p-1$, and let $a\in\{1,\dots, p-1\}$
be a primitive root modulo $p$. Let $\Lambda(p)$ consist of the entry $(p,a,r_1,\dots,r_j)$ followed by the entries of
$\Lambda(s_1),\dots,\Lambda(s_u)$. The conditions for the entries of $\Lambda(s_v)$ remain true in $\Lambda(p)$, since the set $Q$ only
grows. For the first entry, every $r_l$ is some $s_v$, which belongs to $Q$ as the first number of the first entry of $\Lambda(s_v)$, and
the two congruences hold by the proof of (1). So $\Lambda(p)$ is a Pratt certificate that certifies $p$, and all its integers lie in
$\{1,\dots,p\}$.

Let $N(p)$ be the number of entries of $\Lambda(p)$; so $N(2)=1$ and $N(p)=1+N(s_1)+\dots+N(s_u)$. We show $N(p)\leq2\log_2p-1$ by
induction. For $p=2$ both sides are $1$. Let $p\geq3$. If $u=1$, then $p-1$ is even and a power of $s_1$, so $s_1=2$ and
$N(p)=2\leq2\log_23-1$. If $u\geq2$, then by induction and since $s_1\cdots s_u\leq p-1$,

$$
\begin{aligned}
N(p)&\leq1+\sum_{v=1}^u(2\log_2s_v-1)=1-u+2\log_2(s_1\cdots s_u)\\
&\leq-1+2\log_2(p-1)<2\log_2p-1.
\end{aligned}
$$

An entry $(q,a,r_1,\dots,r_j)$ of $\Lambda(p)$ has $q\leq p$, $a<p$, and $j\leq\log_2(q-1)<\ell(p)$, since each $r_l\geq2$; as $|\langle
r\rangle|=1+\ell(r)\leq2+\log_2r$, its size is at most

$$
2+2(1+\ell(p))+2j+\log_2(q-1)\leq4+5\ell(p).
$$

With $N(p)\leq2\log_2p-1<2\ell(p)$ we obtain $|\langle\Lambda(p)\rangle|\leq2+2\ell(p)(4+5\ell(p))\leq10(1+\ell(p))^2=10|\langle
p\rangle|^2$.

(3) Given $(n,w)$, the verifier checks that $w$ is the word of a datum ({prf:ref}`lem-polynomial-time-closure`(5)), that this datum is a
sequence $(E_1,\dots,E_k)$ of sequences of integers with at least two entries each, that all first entries $q_i$ are at least $2$, and then,
for each $i$, that every $r_{i,l}$ is equal to some $q_{i'}$, that the product of the $r_{i,l}$ is $q_i-1$, that $a_i^{q_i-1}\bmod q_i=1$,
and that $a_i^{e}\bmod q_i\neq1$ for the quotient $e$ of $q_i-1$ by $r_{i,l}$, for each $l$; finally it checks that $n$ is equal to some
$q_i$. The number of comparisons and of arithmetic operations is bounded by a polynomial in $|w|$, and every number other than $n$ that
occurs, including the partial products of the $r_{i,l}$ and the squares in the computation of the powers, has a size bounded by $2|w|+2$; so
by {prf:ref}`lem-polynomial-time-closure`, {prf:ref}`prop-integer-arithmetic-polynomial-time`, and
{prf:ref}`prop-modular-polynomial-time`(3) the verifier works in polynomial time. By (2), the integers $n$ that have a certificate in this
sense are exactly the prime numbers, and a prime number $p$ has one of length at most $10|\langle p\rangle|^2$. So this set is a verifier
for the set of the prime numbers, with $B=\Sigma$ and $q(m)=10m^2$.

(4) For $v=(p_1,\dots,p_k)$ the certificates are the words of the Pratt certificates that certify every $p_i$; they are checked as in (3).
If all $p_i$ are prime numbers, the entries of $\Lambda(p_1),\dots,\Lambda(p_k)$, one after the other, form a Pratt certificate that
certifies all of them, and its size is at most $2+\sum_i10|\langle p_i\rangle|^2\leq10|\langle v\rangle|^2$, because $|\langle
v\rangle|=2+\sum_i|\langle p_i\rangle|$. If some $p_i$ is not a prime number, no Pratt certificate certifies it, by (2).
:::

(sec-arithmetic-circuits)=
## Arithmetic circuits

:::{prf:definition} Arithmetic and Boolean circuits
:label: def-arithmetic-circuit

Let $k\in\mathbb{N}$ and $s\geq1$. An *arithmetic circuit* of length $s$ in the variables $y_1,\dots,y_k$ is a sequence
$C=(\gamma_1,\dots,\gamma_s)$ of *gates*, where each gate $\gamma_i$ is a variable $y_j$ with $1\leq j\leq k$, a constant $c\in\mathbb{Q}$,
or one of $\gamma_{i'}+\gamma_{i''}$, $\gamma_{i'}-\gamma_{i''}$, and $\gamma_{i'}\gamma_{i''}$ with $1\leq i',i''<i$. The polynomials
$P_1,\dots,P_s\in\mathbb{Q}[y_1,\dots,y_k]$ of the gates are defined in this order: $P_i$ is $y_j$, $c$, $P_{i'}+P_{i''}$, $P_{i'}-P_{i''}$,
or $P_{i'}P_{i''}$, respectively. The circuit *computes* the polynomial $P_C=P_s$. Write each constant as $a/b$ with integers $a$ and
$b\geq1$ that are coprime. Let $p$ be a prime number that divides none of these denominators $b$, and let $z\in\mathbb{Z}^k$. The *values
modulo $p$* of the gates at $z$ are the elements $v_1,\dots,v_s$ of $\mathbb{Z}/p\mathbb{Z}$ defined in the same way, with the class of
$z_j$ for the variable $y_j$, the class of $ab'$ with $bb'\equiv1\pmod p$ for the constant $a/b$, and the operations of
$\mathbb{Z}/p\mathbb{Z}$; then $v_s$ is the *value of $C$ modulo $p$ at $z$*.

A *Boolean circuit* of length $s$ in $k$ variables is a sequence of gates $\gamma_i$, each a variable $y_j$ with $1\leq j\leq k$, a constant
$0$ or $1$, or one of $\neg\gamma_{i'}$, $\gamma_{i'}\wedge\gamma_{i''}$, and $\gamma_{i'}\vee\gamma_{i''}$ with $1\leq i',i''<i$. Its
values at $a\in\{0,1\}^k$ are defined by $\beta_i=a_j$, $c$, $1-\beta_{i'}$, $\beta_{i'}\beta_{i''}$, and $\max(\beta_{i'},\beta_{i''})$,
respectively, and the circuit computes the function $a\mapsto\beta_s$.

A circuit is identified with the datum $(k,\delta_1,\dots,\delta_s)$ in which $\delta_i$ is $(0,j)$ for the variable $y_j$, $(1,a,b)$ for an
arithmetic constant $a/b$ and $(1,c)$ for a Boolean constant $c$, and $(2,i',i'')$, $(3,i',i'')$, and $(4,i',i'')$ for the sum, the
difference, and the product, respectively $(2,i',i'')$, $(3,i',i'')$, and $(4,i')$ for $\wedge$, $\vee$, and $\neg$.
:::

:::{prf:lemma} Degree and height of the polynomial of a circuit
:label: lem-circuit-degree-height

Let $C$ be an arithmetic circuit of length $s$ in $k$ variables, with the polynomials $P_1,\dots,P_s$ of its gates. Let $d\geq1$ be the
product of the denominators $b$ of its constant gates $a/b$, written as in {prf:ref}`def-arithmetic-circuit`, and let $H\geq1$ be an integer
with $d\leq2^H$ and $|a|d/b\leq2^H$ for every constant $a/b$ of $C$. For $i=1,\dots,s$ put $N_i=d^{2^{i-1}}P_i$, and for a polynomial $F$
with integral coefficients let $\|F\|$ be the sum of the absolute values of its coefficients.

1. The total degree of $P_i$ is at most $2^{i-1}$.
1. The polynomial $N_i$ has integral coefficients, and $\|N_i\|\leq2^{H2^i}$.
1. Let $z\in\mathbb{Z}^k$. Then $N_i(z)$ is an integer, and $P_i(z)=N_i(z)/d^{2^{i-1}}$. If $|z_j|\leq2^H$ for all $j$, then
   $|N_i(z)|\leq2^{H2^i}$.
1. Let $p$ be a prime number that does not divide $d$, let $\delta\in\mathbb{Z}$ satisfy $d\delta\equiv1\pmod p$, and let
   $z\in\mathbb{Z}^k$. Then the value of $C$ modulo $p$ at $z$ is the class of $N_s(z)\delta^{2^{s-1}}$. In particular it is not $0$ if and
   only if $p$ does not divide $N_s(z)$, and in this case $P_C(z)\neq0$.

If $|a|\leq2^h$ and $b\leq2^h$ for all constants $a/b$ of $C$, with an integer $h\geq1$, then $H=hs$ satisfies the hypothesis.
:::

:::{prf:proof}
(1) Variables and constants have total degree at most $1=2^0\leq2^{i-1}$. For a sum or a difference with $i',i''\leq i-1$ the degree is at
most $\max(2^{i'-1},2^{i''-1})\leq2^{i-1}$, and for a product at most $2^{i'-1}+2^{i''-1}\leq2\cdot2^{i-2}=2^{i-1}$, by induction.

(2) and (3) We use induction on $i$; the bounds of (3) are proved together with those of (2), with $|N_i(z)|$ in place of $\|N_i\|$ and the
same computation. For a variable, $N_i=d^{2^{i-1}}y_j$ has $\|N_i\|=d^{2^{i-1}}\leq2^{H2^{i-1}}$, and
$|N_i(z)|\leq2^{H2^{i-1}}2^H\leq2^{H2^i}$. For a constant $a/b$,

$$
N_i=d^{2^{i-1}-1}\cdot\frac{ad}b
$$

is an integer, since $b$ divides $d$, of absolute value at most $2^{H(2^{i-1}-1)}2^H\leq2^{H2^i}$. For a sum or a difference,

$$
N_i=d^{2^{i-1}-2^{i'-1}}N_{i'}\pm d^{2^{i-1}-2^{i''-1}}N_{i''},
$$

where the exponents are at least $0$ because $i',i''\leq i-1$; so $N_i$ has integral coefficients and

$$
\|N_i\|\leq2^{H(2^{i-1}-2^{i'-1})}2^{H2^{i'}}+2^{H(2^{i-1}-2^{i''-1})}2^{H2^{i''}}\leq2\cdot2^{H(2^{i-1}+2^{i-2})}\leq2^{H2^i},
$$

since $1\leq H2^{i-2}$ for $i\geq2$. For a product,

$$
N_i=d^{2^{i-1}-2^{i'-1}-2^{i''-1}}N_{i'}N_{i''},
$$

where the exponent is at least $0$ because $2^{i'-1}+2^{i''-1}\leq2^{i-1}$, and since $\|FG\|\leq\|F\|\|G\|$,

$$
\|N_i\|\leq2^{H(2^{i-1}-2^{i'-1}-2^{i''-1})}2^{H2^{i'}}2^{H2^{i''}}=2^{H(2^{i-1}+2^{i'-1}+2^{i''-1})}\leq2^{H2^i}.
$$

For $z\in\mathbb{Z}^k$, the number $N_i(z)$ is an integer because $N_i$ has integral coefficients, and $P_i(z)=N_i(z)/d^{2^{i-1}}$ by the
definition of $N_i$.

(4) The prime $p$ divides none of the denominators $b$, since they divide $d$, so the values modulo $p$ are defined. We show by induction
that $v_i$ is the class of $N_i(z)\delta^{2^{i-1}}$; we use $(d\delta)^e\equiv1\pmod p$ for $e\geq0$. For a variable,
$N_i(z)\delta^{2^{i-1}}=(d\delta)^{2^{i-1}}z_j\equiv z_j$. For a constant $a/b$, the integer $b'=\frac db\delta$ satisfies
$bb'=d\delta\equiv1$, and $N_i\delta^{2^{i-1}}=(d\delta)^{2^{i-1}-1}a\frac db\delta\equiv ab'$. For a sum, a difference, or a product, the
formulas for $N_i$ in the proof of (2), multiplied by $\delta^{2^{i-1}}$, give $N_i(z)\delta^{2^{i-1}}\equiv N_{i'}(z)\delta^{2^{i'-1}}\pm
N_{i''}(z)\delta^{2^{i''-1}}$, respectively $\equiv N_{i'}(z)\delta^{2^{i'-1}}N_{i''}(z)\delta^{2^{i''-1}}$, which is $v_{i'}\pm v_{i''}$,
respectively $v_{i'}v_{i''}$. As $\delta$ is invertible modulo $p$, the class of $N_s(z)\delta^{2^{s-1}}$ is $0$ if and only if $p$ divides
$N_s(z)$; if it does not, then $N_s(z)\neq0$, and $P_C(z)=N_s(z)/d^{2^{s-1}}\neq0$ by (3).

Finally, if $|a|,b\leq2^h$ for all constants, then $d$ is a product of at most $s$ numbers at most $2^h$, one for each constant gate, so
$d\leq2^{hs}$, and for a constant gate $a/b$ the number $d/b$ is a product of at most $s-1$ of them, so $|a|d/b\leq2^h2^{h(s-1)}=2^{hs}$.
:::

:::{prf:proposition} Nonvanishing of the polynomial of a circuit
:label: prop-circuit-nonvanishing

Let $k\in\mathbb{N}$, and let $y_1,\dots,y_k$ be variables.

1. Let $D\in\mathbb{N}$, and let $P\neq0$ be a polynomial in $y_1,\dots,y_k$ with rational coefficients and total degree at most $D$. Then
   $P(z)\neq0$ for some $z\in\{0,1,\dots,D\}^k$ with $z_j=0$ for every $j$ such that $y_j$ does not occur in $P$. If $P=P_C$ for an
   arithmetic circuit $C$ of length $s$, one may take $D=2^{s-1}$, and $z_j=0$ for every $j$ such that $y_j$ is not a gate of $C$.
1. Let $C$, $s$, $d$, and $H$ be as in {prf:ref}`lem-circuit-degree-height`, let $z\in\mathbb{Z}^k$ satisfy $|z_j|\leq2^H$ for all $j$ and
   $P_C(z)\neq0$, and let $N_0\neq0$, $h_0\geq1$, and $L\geq0$ be integers with $|N_0|<2^{h_0}$. Put $K=H(2^s+1)+h_0$. Then there is a prime
   number $p$ with $L<p\leq(K+L+1)^2$ that divides neither $d$ nor $N_0$ and such that the value of $C$ modulo $p$ at $z$ is not $0$.
1. The map that sends a triple $(C,z,p)$ of an arithmetic circuit $C$ in $k$ variables, a vector $z\in\mathbb{Z}^k$, and a prime number $p$
   that divides none of the denominators of the constants of $C$ to the value of $C$ modulo $p$ at $z$, as an element of $\{0,\dots,p-1\}$,
   is computable in polynomial time, and so is the map that sends a pair $(C,a)$ of a Boolean circuit $C$ in $k$ variables and a vector
   $a\in\{0,1\}^k$ to the value of $C$ at $a$.
1. The set of the arithmetic circuits $C$ with $P_C\neq0$ belongs to $\mathsf{NP}$, with the encoding of {prf:ref}`def-data-encoding`.
:::

:::{prf:proof}
(1) Let $J$ be the set of the $j$ such that $y_j$ occurs in $P$. If $J$ is empty, $P$ is a nonzero constant and $z=0$ will do. Otherwise
regard $P$ as a polynomial in the variables $y_j$ with $j\in J$. Its degree in each of them is at most $D<|\{0,\dots,D\}|$, so by
{prf:ref}`lem-polynomial-vanishing-grid`, applied to the integral domain $\mathbb{Q}$ and the sets $\{0,\dots,D\}$, there is a point of
$\{0,\dots,D\}^J$ at which $P$ is not $0$; we extend it by $z_j=0$ for $j\notin J$. If $P=P_C$, the total degree is at most $2^{s-1}$ by
{prf:ref}`lem-circuit-degree-height`(1), and only variables that are gates of $C$ occur in $P_C$, by the definition of the polynomials of
the gates.

(2) By {prf:ref}`lem-circuit-degree-height`(3) the integer $N_s(z)$ is not $0$ and $|N_s(z)|\leq2^{H2^s}$. So $N=dN_0N_s(z)$ is a nonzero
integer with $|N|<2^H2^{h_0}2^{H2^s}=2^K$. By {prf:ref}`cor-prime-avoiding-integer`(2), with $k=K\geq1$, there is a prime number $p$ with
$L<p\leq(K+L+1)^2$ that does not divide $N$. Then $p$ divides none of $d$, $N_0$, and $N_s(z)$, and by
{prf:ref}`lem-circuit-degree-height`(4) the value of $C$ modulo $p$ at $z$ is not $0$.

(3) The loop runs over the gates and appends the value of each gate to the list of the values found so far: the class of $z_j$, reduced by
{prf:ref}`prop-modular-polynomial-time`(2); for a constant $a/b$ the product of $a\bmod p$ with the inverse of $b$ modulo $p$ from
{prf:ref}`prop-modular-polynomial-time`(2), reduced modulo $p$; or the sum, the difference, or the product of two values found before,
reduced modulo $p$. There are $s$ iterations, and all values are smaller than $p$. For Boolean circuits the same loop works with the values
$0$ and $1$.

(4) For a circuit $C$ in $k$ variables, the certificates are the words of the triples $(u,p,\Lambda)$ in which $u$ is a sequence of pairs
$(j,c)$ of integers with $1\leq j\leq k$, $p$ is an integer that divides none of the denominators of the constants of $C$, $\Lambda$ is a
Pratt certificate that certifies $p$, and the value of $C$ modulo $p$ at the point $z$ with $z_j=c$ for the first pair $(j,c)$ of $u$ with
first entry $j$, and $z_j=0$ if there is no such pair, is not $0$. The verifier computes this value by the loop of (3), in which the value
of a variable gate $y_j$ is looked up in $u$; the other conditions are checked with {prf:ref}`lem-polynomial-time-closure`(5),
{prf:ref}`prop-primality-certificates`(3), and {prf:ref}`prop-modular-polynomial-time`(2); so it works in polynomial time.

If $(u,p,\Lambda)$ is a certificate for $C$, then $p$ is a prime number by {prf:ref}`prop-primality-certificates`(2), it does not divide $d$
by {prf:ref}`thm-euclid-lemma`(1), and $P_C(z)\neq0$ by {prf:ref}`lem-circuit-degree-height`(4); so $P_C\neq0$. Conversely let $P_C\neq0$,
let $m$ be the size of $C$, and let $h\geq1$ be the largest of the numbers $1$, $\ell(|a|)$, and $\ell(b)$ for the constants $a/b$ of $C$,
so that $|a|,b\leq2^h$, and put $H=hs$; here $s\leq m$ and $h\leq m$. By (1) there is $z\in\{0,\dots,2^{s-1}\}^k$ with $P_C(z)\neq0$ and
$z_j=0$ unless $y_j$ is a gate of $C$, and $|z_j|\leq2^{s-1}\leq2^H$. By (2), with $N_0=1$, $h_0=1$, and $L=0$, there is a prime number
$p\leq(K+1)^2$, with $K=hs(2^s+1)+1$, that divides no denominator of a constant and such that the value of $C$ modulo $p$ at $z$ is not $0$.
Let $u$ consist of the pairs $(j,z_j)$ for the at most $s$ indices $j$ of the variable gates, and let $\Lambda$ certify $p$ as in
{prf:ref}`prop-primality-certificates`(2). Then $\ell(z_j)\leq s$, $\ell(j)\leq m$, $\ell(p)\leq2\ell(K+1)\leq2(2m+\ell(m)+3)$, because
$K+1\leq hs2^{s+1}+2\leq2^{h+\ell(s)+s+2}$, and $|\langle\Lambda\rangle|\leq10(1+\ell(p))^2$. So the certificate has a length bounded by a
polynomial in $m$.
:::

% history

In 1965 Edmonds contrasted algorithms whose difficulty increases only algebraically with the size of the problem with those of exponential
order, and observed that many problems seemed to have only algorithms of the second kind {cite:p}`Edmonds1965`, as quoted in (Section 1.6.4,
p. 28 of {cite}`AroraBarak2009`). In 1971 Cook proved that every language in NP reduces in polynomial time to the problem of recognising
tautologies in disjunctive normal form {cite:p}`Cook1971`, (p.
62 of {cite}`AroraBarak2009`); his reductions were computations in polynomial time with an oracle for the second set (Exercise 2.14, p. 65
of {cite}`AroraBarak2009`). Levin defined the notion independently, with the emphasis on search problems, in a paper of 1973 (p. 62 of
{cite}`AroraBarak2009`).

In 1972 Karp defined the reducibility of {prf:ref}`def-polynomial-time-reduction` by functions computable in polynomial time (Definition 3,
p. 88 of {cite}`Karp1972`), defined NP by existential quantification over certificates of polynomial length (Definition 4, p. 91 of
{cite}`Karp1972`), stated Cook's theorem for this reducibility, remarking that Cook had used a weaker one but that his proof gives this form
(Theorem 2, p. 92 of {cite}`Karp1972`), and called a language complete if it lies in NP and satisfiability reduces to it (Definition 5, p.
93 of {cite}`Karp1972`). He proved the completeness of a list of $21$ problems (p. 62 of {cite}`AroraBarak2009`), among them satisfiability
with at most three literals in each clause, the clique problem, and the chromatic number problem, in which the number of colours is part of
the input (Main Theorem, pp. 94–95 of {cite}`Karp1972`).

Pratt proved that the primes belong to NP. In his proof system every prime $p$ has a proof of at most
$\lceil4\log_2p\rceil$ lines (Theorems 1 and 2, pp. 216–217, and p. 219 of {cite}`Pratt1975`). The certificate format and the bounds in
{prf:ref}`prop-primality-certificates` are proved here. See also (Exercise 2.5, p. 64 of {cite}`AroraBarak2009`).
In 1976 Garey, Johnson, and Stockmeyer reduced
satisfiability with at most three literals in each clause to $3$-colourability (Theorem 2.1, p. 248 of {cite}`GareyJohnsonStockmeyer1976`);
before, only colourability with a number of colours that is part of the input had been known to be NP-complete (p. 247 of
{cite}`GareyJohnsonStockmeyer1976`). They also reduced $3$-colourability to $3$-colourability of planar graphs (Theorem 2.2, p. 249 of
{cite}`GareyJohnsonStockmeyer1976`) and showed that it remains NP-complete for planar graphs in which every vertex has at most four
neighbours (p. 247 of {cite}`GareyJohnsonStockmeyer1976`).

In 1988 Krentel defined metric reductions, the class $\mathrm{OptP}$ of the largest outputs of nondeterministic machines that work in
polynomial time, and the classes $\mathsf{FP}^{\mathrm{SAT}}[z(n)]$ (pp. 492–493 and 500 of {cite}`Krentel1988`). He proved the completeness
of the maximum satisfying assignment and of the clique number stated in {prf:ref}`thm-krentel-complete`, together with that of the
travelling salesperson problem, the knapsack problem, and the chromatic number, among others (Theorems 2.1 and 2.2, pp. 494–495 and 498,
Theorem 3.1, p. 501, and p. 500 of {cite}`Krentel1988`), and he showed that $\mathsf{FP}^{\mathrm{SAT}}[O(\log
n)]=\mathsf{FP}^{\mathrm{SAT}}[n^{O(1)}]$ would imply $\mathsf{P}=\mathsf{NP}$ (Theorem 4.1, p. 505 of {cite}`Krentel1988`).

The polynomial of an arithmetic circuit of length $s$ has degree at most $2^s$, and its values at integral points can have exponentially
many binary digits; for the randomised test whether such a polynomial is zero, the circuit is therefore evaluated modulo a randomly chosen
integer (Section 7.2.3, pp. 129–130 of {cite}`AroraBarak2009`). The deterministic counterparts on this page use
{prf:ref}`lem-polynomial-vanishing-grid` in place of the random point and a prime number whose existence is guaranteed by
{prf:ref}`cor-prime-avoiding-integer`.

Lupini's preprint, which has not been refereed, represents the polynomial conditions in its certificates for homomorphisms onto virtually
abelian groups by division-free arithmetic circuits with rational constants, bounds the degree and the lengths of the coefficients of their
polynomials (Section 11.4, p. 49 of {cite}`LupiniEpimorphism2026`), and proves that such a condition, if it can be satisfied, can be
satisfied with a value that is not zero modulo a prime number of polynomial length (Theorem 11.6, pp. 49–54, and Proposition 11.16, pp.
63–64 of {cite}`LupiniEpimorphism2026`); {prf:ref}`lem-circuit-degree-height` and {prf:ref}`prop-circuit-nonvanishing` follow these
arguments, with the degree bound $2^{s-1}$ in place of $2^s$. The preprint states that primality is checked in polynomial time without
giving a source; within NP, Pratt certificates suffice for this step, and {prf:ref}`cor-prime-avoiding-integer` supplies the elementary
bound for prime numbers to which it refers. It also uses the completeness theorems of Krentel for the clique number and the maximum
satisfying assignment, and the reduction of Garey, Johnson, and Stockmeyer (Theorem 11.15, pp. 62–63, and Theorem 11.18, pp. 66–67 of
{cite}`LupiniEpimorphism2026`).

% formalisation-note

Mathlib defines computability in polynomial time for its machines with several stacks in
`Mathlib/Computability/TuringMachine/Computable.lean` (by Pim Spelier and Daan van Gent), but has no class NP, no reductions in polynomial
time, and no oracles for these machines. The criterion of {prf:ref}`prop-primality-certificates`(1) is in
`Mathlib/NumberTheory/LucasPrimality.lean` (by Bolton Bailey), without the certificates and their length. A probabilistic form of
{prf:ref}`prop-circuit-nonvanishing`(1) is in `Mathlib/Algebra/MvPolynomial/SchwartzZippel.lean` (by Bolton Bailey, Yaël Dillies, and Andrew
Yang). Tau Ceti has arithmetic circuits over commutative semirings, without subtraction gates, and the degree bound of
{prf:ref}`lem-circuit-degree-height`(1) in `TauCeti/Computability/AlgebraicCircuit/Basic.lean`; the bounds for the coefficients, the values
modulo a prime number, the detecting prime, and the complexity classes of this page are not formalised.
