(sec-sir-model)=
# The SIR epidemic model

The SIR epidemic model divides a closed population into three groups according to whether a person is susceptible, infectious, or recovered.
The fraction of infectious people can start to fall while most people are still susceptible. The threshold for this change depends on the
rates of transmission and recovery.

This page contains the following statements.

* {prf:ref}`def-sir-model`: the equations for the three fractions.
* {prf:ref}`prop-sir-solution`: existence, uniqueness, and a relation between the susceptible and recovered fractions.
* {prf:ref}`thm-sir-final-size`: the final size of the epidemic.
* {prf:ref}`thm-sir-peak`: the threshold for an increase and the largest infectious fraction.

:::{prf:definition} SIR model
:label: def-sir-model

In the *SIR model* the fractions $S$, $I$, and $R$ of a population that are susceptible, infectious, and recovered satisfy

$$
S'=-\beta SI,\qquad I'=(\beta S-\gamma)I,\qquad R'=\gamma I.
$$

The transmission rate $\beta$ and the recovery rate $\gamma$ are positive constants. The only transitions are from susceptible to infectious
at rate $\beta I$ per susceptible person and from infectious to recovered at rate $\gamma$ per infectious person.
We take $S(0)=s$, $I(0)=i$, and $R(0)=0$, where $s,i>0$ and $s+i=1$.
:::

:::{prf:proposition} Solution of the SIR equations
:label: prop-sir-solution

The initial value problem of {prf:ref}`def-sir-model` has a unique solution on $[0,\infty)$. For all $t\ge0$,

$$
S(t)+I(t)+R(t)=1,\qquad S(t)=s\exp(-\beta R(t)/\gamma).
$$

Both $S$ and $I$ are positive. The function $S$ is strictly decreasing and $R$ is strictly increasing.
:::

:::{prf:proof}
The field on $\mathbb{R}^3$ is locally Lipschitz. Indeed, where the coordinates have absolute value at most $M$,

$$
|SI-\widetilde S\widetilde I|\le M(|S-\widetilde S|+|I-\widetilde I|),
$$

and the other terms are linear. Take the unique maximal solution given by {prf:ref}`thm-maximal-solution-ode`.
On its interval the derivatives of $S+I+R$ and $S\exp(\beta R/\gamma)$ vanish, which gives both identities and the positivity of $S$.

If $I$ vanished at any time, the constant solution through that point would agree with the maximal solution by
{prf:ref}`thm-maximal-solution-ode`, contrary to $i>0$. Thus $I$ stays positive by continuity. The signs of $S'$ and $R'$ now give the
strict monotonicity. In particular $R(t)\ge0$ for $t\ge0$, so all three coordinates stay in $[0,1]$ in forward time.
Since the field is defined for all times and states and is bounded on bounded sets, {prf:ref}`cor-bounded-solutions-ode`(2)
rules out a finite right endpoint.
:::

:::{prf:theorem} Final size of the epidemic
:label: thm-sir-final-size

In the SIR model of {prf:ref}`def-sir-model`, the limits of $S$, $I$, and $R$ as $t\to\infty$ are $1-r$, $0$, and $r$, respectively.
The final size $r$, the fraction ever infected including those infectious at time zero, is the unique solution in $(0,1)$ of

$$
1-r=s\exp(-\beta r/\gamma).
$$

Moreover $1-r<\gamma/\beta$.
:::

:::{prf:proof}
By {prf:ref}`prop-sir-solution`, $R$ increases to its supremum $r\le1$. Indeed, for each $\varepsilon>0$ it exceeds
$r-\varepsilon$ at some time and at all later times. Since $R(0)=0$ and the increase is strict, $r>0$.
Put $h(x)=1-x-s\exp(-\beta x/\gamma)$. Then $I(t)=h(R(t))$ tends to $h(r)\ge0$.
If $h(r)>0$, then $R'\ge\gamma h(r)/2$ from some time onwards, contradicting boundedness by the mean value theorem.
Thus $h(r)=0$, and $1-r=s\exp(-\beta r/\gamma)>0$ is the limit of $S$.

For any positive zero $u$ of $h$, the mean value theorem gives $h'(c)=-i/u$ for some $0<c<u$, since $h(0)=i$.
The derivative $h'(x)=-1+(\beta/\gamma)s\exp(-\beta x/\gamma)$ is strictly decreasing, so $h'(u)<0$ and there is no larger zero.
Taking $u=r$ gives $-1+(\beta/\gamma)(1-r)<0$.
:::

:::{prf:theorem} Peak of the infectious fraction
:label: thm-sir-peak

In the SIR model of {prf:ref}`def-sir-model`, put $q=\gamma/\beta$.
If $s\le q$, then $I$ is strictly decreasing on $[0,\infty)$ and has maximum $i$.
If $s>q$, there is a unique $T>0$ with $S(T)=q$. Then $I$ is strictly increasing on $[0,T]$ and strictly decreasing on $[T,\infty)$, with

$$
I(T)=1-q-q\log(s/q).
$$

:::

:::{prf:proof}
By {prf:ref}`prop-sir-solution`, $I'=\beta(S-q)I$ has the sign of $S-q$ and $S$ is strictly decreasing.
If $s\le q$, this sign is negative for every $t>0$, even when $I'(0)=0$.
If $s>q$, the limit of $S$ is less than $q$ by {prf:ref}`thm-sir-final-size`, so continuity and strict decrease give exactly one crossing.
The signs on each side give the asserted monotonicity by {prf:ref}`thm-derivative-monotone`.
At the crossing $q=s\exp(-R(T)/q)$, so $R(T)=q\log(s/q)$. Subtracting $S(T)$ and $R(T)$ from one gives the formula.
:::

% history

In Remark 2 of {cite}`Yoshida2022SIR`, Yoshida credits Kermack and McKendrick with studying the equation for the recovered fraction when nobody
has recovered at the initial time. The equations here are those of Yoshida's preprint on p. 2 of {cite}`Yoshida2022SIR` with total population one.
For $s>\gamma/\beta$, Yoshida gives the peak and the limiting fractions in Theorems 3–5 of {cite}`Yoshida2022SIR`.
For $s\le\gamma/\beta$, he shows that $I$ decreases to zero in Remark 5 of {cite}`Yoshida2022SIR`.
{prf:ref}`thm-sir-final-size` derives all three limits by the same argument in both cases.
Here {prf:ref}`prop-sir-solution` uses continuation of bounded solutions in place of the integral formula in
Theorem 2 of {cite}`Yoshida2022SIR`.
