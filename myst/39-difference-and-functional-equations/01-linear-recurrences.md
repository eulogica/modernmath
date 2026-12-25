(sec-linear-recurrences)=
# Linear recurrence sequences

A linear recurrence sequence is a sequence in which each term, from some fixed index onward, is a fixed linear combination of the preceding terms. The sequence given by $u(0)=0$, $u(1)=1$, and $u(n+2)=u(n+1)+u(n)$ is the sequence of Fibonacci numbers.

Over a commutative semiring there is exactly one solution with given initial values (Theorem {prf:ref}`thm-linear-recurrence-unique`), and the solutions form a free semimodule of rank equal to the order. When the coefficients lie in a field, that rank is the dimension of the solution space (Theorem {prf:ref}`thm-linear-recurrence-dimension`). Over a commutative ring, a geometric sequence $n\mapsto q^n$ is a solution if and only if $q$ is a root of the characteristic polynomial (Theorem {prf:ref}`thm-geometric-solution-root`).

This page contains the following statements.

* Definition {prf:ref}`def-linear-recurrence`: a linear recurrence over a commutative semiring.
* Definition {prf:ref}`def-linear-recurrence-solution`: a solution sequence.
* Theorem {prf:ref}`thm-linear-recurrence-unique`: existence and uniqueness for prescribed initial values.
* Theorem {prf:ref}`thm-linear-recurrence-dimension`: the solution semimodule is free of rank equal to the order.
* Definition {prf:ref}`def-characteristic-polynomial`: the characteristic polynomial, over a commutative ring.
* Theorem {prf:ref}`thm-geometric-solution-root`: geometric solutions and roots.

Throughout, $\mathbb{N}=\{0,1,2,\dots\}$. An empty sum is $0$.

:::{prf:definition} Linear recurrence
:label: def-linear-recurrence

Let $R$ be a commutative semiring, and let $n\in\mathbb{N}$. A *linear recurrence* of order $n$ over $R$ is a family $(a_i)_{0\le i<n}$ of elements of $R$, the coefficients of the recurrence. The order may be zero, in which case there are no coefficients.
:::

:::{prf:definition} Solution of a linear recurrence
:label: def-linear-recurrence-solution

Let $(a_i)_{0\le i<n}$ be a linear recurrence over a commutative semiring $R$. A sequence $u\colon\mathbb{N}\to R$ is a *solution* when, for every $m\in\mathbb{N}$,
$$
u(m+n)=\sum_{0\le i<n}a_i\,u(m+i).
$$
:::

:::{prf:theorem} Unique solution with given initial values
:label: thm-linear-recurrence-unique

Let $(a_i)_{0\le i<n}$ be a linear recurrence over a commutative semiring $R$, and let $(c_i)_{0\le i<n}$ be a family of elements of $R$. There is exactly one solution $u$ with $u(i)=c_i$ for every $i<n$.
:::

:::{prf:proof}
Define $u\colon\mathbb{N}\to R$ by $u(i)=c_i$ for $i<n$, and, for $m\ge n$,
$$
u(m)=\sum_{0\le i<n}a_i\,u(m-n+i).
$$
The right-hand side uses only values of $u$ at integers strictly less than $m$, so the recursion is well founded. For this sequence the relation in Definition {prf:ref}`def-linear-recurrence-solution` at the index $m$ is the recursive clause at $m+n$. Thus $u$ is a solution, and it has the prescribed initial values.

If $v$ is any solution with the same initial values, then $v(i)=u(i)$ for $i<n$. If $v$ and $u$ agree at all integers less than some $m\ge n$, the common recurrence forces $v(m)=u(m)$. By induction $v=u$.
:::

:::{prf:theorem} Rank of the solution space
:label: thm-linear-recurrence-dimension

Let $(a_i)_{0\le i<n}$ be a linear recurrence over a commutative semiring $R$. The set $S$ of solutions is a subsemimodule of the semimodule of all sequences $\mathbb{N}\to R$. The map sending a solution to its first $n$ values is an isomorphism of this semimodule onto the semimodule $R^n$ of $n$-tuples. In this sense $S$ is free of rank $n$.

If, in addition, $R$ is a field, then $S$ is a vector space over $R$ of dimension $n$.
:::

:::{prf:proof}
The set of all sequences is a semimodule under pointwise addition and scalar multiplication. Indeed $R$ is a semimodule over itself, the product supplying the scalar multiplication, and the functions from a set to a semimodule form a semimodule under pointwise operations (Example {prf:ref}`ex-semimodules`). The zero sequence is a solution. If $u$ and $v$ are solutions and $r\in R$, the distributive law in $R$ gives, for every $m$,
$$
\begin{aligned}
(u+v)(m+n)&=\sum_{0\le i<n}a_i\bigl(u(m+i)+v(m+i)\bigr),\\
(ru)(m+n)&=\sum_{0\le i<n}a_i\bigl(r\,u(m+i)\bigr),
\end{aligned}
$$
where the second identity also uses that multiplication in $R$ is commutative. So $S$ is a subsemimodule.

Let $\Phi\colon S\to R^n$ send $u$ to $(u(0),\dots,u(n-1))$, with the understanding that $R^0$ is a singleton when $n=0$. Addition and scalar multiplication of sequences are pointwise, so $\Phi$ preserves them. It is bijective by Theorem {prf:ref}`thm-linear-recurrence-unique`. The inverse sends a tuple to the unique solution with those initial values. The sum of two solutions is the solution whose initial values are the sums of the initial values, and likewise for scalar multiplication, so the inverse preserves the operations. Thus $\Phi$ is an isomorphism of semimodules, and $S$ is free of rank $n$.

Now let $R$ be a field. Then every sequence has an additive inverse, the inverse of a solution is a solution, and $S$ is a vector space over $R$. The space $R^n$ has dimension $n$ (Example {prf:ref}`ex-vector-space-examples`). An isomorphism of vector spaces preserves dimension (Theorem {prf:ref}`thm-classification-by-dimension`), and $\Phi$ is such an isomorphism. The dimension is that of Definition {prf:ref}`def-dimension`.
:::

:::{prf:definition} Characteristic polynomial
:label: def-characteristic-polynomial

Let $R$ be a commutative ring, and let $(a_i)_{0\le i<n}$ be a linear recurrence over $R$. Its *characteristic polynomial* is the polynomial
$$
\chi(X)=X^n-\sum_{0\le i<n}a_i X^i
$$
with coefficients in $R$. For $q\in R$, the value $\chi(q)$ is $q^n-\sum_{0\le i<n}a_i q^i$, where $q^0=1$. The element $q$ is a *root* of $\chi$ when $\chi(q)=0$.
:::

:::{prf:theorem} Geometric solutions
:label: thm-geometric-solution-root

Let $(a_i)_{0\le i<n}$ be a linear recurrence over a commutative ring $R$, with characteristic polynomial $\chi$, and let $q\in R$. The geometric sequence $m\mapsto q^m$ is a solution if and only if $q$ is a root of $\chi$.
:::

:::{prf:proof}
Write $u(m)=q^m$. If $u$ is a solution, the relation at $m=0$ is $q^n=\sum_{0\le i<n}a_i q^i$, that is, $\chi(q)=0$.

Conversely, suppose $\chi(q)=0$. Then $q^n=\sum_{0\le i<n}a_i q^i$. For every $m\in\mathbb{N}$, multiply by $q^m$. Commutativity of multiplication gives $q^{m+n}=\sum_{0\le i<n}a_i q^{m+i}$, which is the recurrence for $u$.
:::

% history

This page proves a unique solution of a linear recurrence over a commutative semiring, and that the solution semimodule is free of rank equal to the order. Over a commutative ring, a geometric sequence is a solution exactly when the ratio is a root of the characteristic polynomial. No source stating these hypotheses was opened, so the page does not attribute them.

% formalisation-note

The formalisation note is written in a later pass.
