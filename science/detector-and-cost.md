# Detector errors and the cost of resolving clock correlations

[Science overview](README.md) · [Three-site ring](examples.md#a-three-site-ring) · [Verification](../verification/README.md)

The triangle admits two ways to see the slow mode. A capped mean resolves its lifetime when the false-click probability is comparable to the intrinsic loss per attempt. A shorter binary test detects whether the slow mode is populated. Both readouts start the walker at the monitored site.

## Report errors after projective measurement

At each attempt, the ideal projectors are $`P`$ for a click and $`Q=I-P`$ for a null. The detector reports a click on an ideal null with probability $`\alpha`$. It reports a null on an ideal click with probability $`\beta`$. These errors are independent between probes conditional on their ideal outcomes and independent of the clock. The quantum state still undergoes the ideal projection. A missed click prepares the walker at the monitored site and leaves the clock running.

Let $`U_j`$ be the unitary in interval $`j`$, $`k=1-\alpha`$ and $`b=1-\alpha-\beta`$. The unnormalized map conditional on a reported null is

```math
\mathcal S_j(X)=kQU_jXU_j^\dagger Q+\beta PU_jXU_j^\dagger P.
```

For rank-one $`P`$ and a stationary clock independent of the initial state, define

```math
h_n=\mathbb E\mathrm{tr}\bigl[\mathcal S_n\cdots\mathcal S_1(I)\bigr],
\qquad h_0=D.
```

The reported first-click attempt $`T`$, starting in state $`P`$, satisfies the identities (1).

```math
\Pr(T>n)=\frac{k h_n-h_{n+1}}{b},
\qquad
\mathbb E\min(T,N)=
\frac{D-h_N-\alpha\sum_{n=0}^{N-1} h_n}{b}.
```

Here $`b\ne0`$. The first identity follows by writing $`bP=kI-\mathcal S_0(I)`$ and shifting the $`n+1`$ interval block by stationarity. Summing the survival probabilities gives the second identity. For $`b=0`$ each report clicks with probability $`\alpha`$ independently of the ideal result, so $`\Pr(T>n)=k^n`$.

## Sharp false-click scale on the triangle

Use the three energies $`(-\sqrt3,0,\sqrt3)`$, reference interval $`\pi/\sqrt3`$, and a stationary sign clock that repeats its previous sign with probability $`p`$ and switches with probability $`1-p`$. Its interval offsets are $`\pm\epsilon`$. Assume $`\beta<1`$ is fixed and $`\alpha`$ is small enough that $`b>0`$. The estimates are uniform for $`\beta`$ in a compact subset of $`[0,1)`$ and correspondingly small $`\alpha`$.

Set

```math
\gamma=\frac{9p}{1+p}\epsilon^2.
```

Let $`p>0`$, $`\epsilon\to0`$, $`\alpha/\gamma\to a<\infty`$, and $`N\gamma\to s>0`$. The repeat probability may tend to zero jointly with $`\epsilon`$. The capped mean satisfies (2).

```math
\mathbb E\min(T,N)\longrightarrow
\frac{2}{1-\beta}
+
\frac{1-\exp[-(1+a)s]}{(1-\beta)(1+a)}.
```

Perfect alternation with the same $`\epsilon,\alpha,\beta`$ has limit $`2/(1-\beta)`$. If $`\alpha/\gamma\to\infty`$, the capped-mean difference vanishes uniformly in $`N`$. Thus a nonzero limiting contrast in (2) requires keeping the false-click rate on the intrinsic loss scale. A fixed missed-click probability changes the normalization of the mean. The leading slow loss per attempt is independent of that probability.

### Spectral calculation

Let $`R`$ swap the positive and negative energy states. The detector state and $`I`$ are invariant under $`R`$. Sign symmetry reduces the stationary average of either initial operator to powers of

```math
\mathcal M_p(X)=
p\mathcal S_+(X)+(1-p)\mathcal S_+(RXR).
```

At $`\epsilon=0`$ the dark line is $`d=(1,0,-1)/\sqrt2`$, and the other no-click direction is $`u=(1,-2,1)/\sqrt6`$. The dark population has eigenvalue $`k`$. On the bright and click populations the map has matrix

```math
\begin{pmatrix}
k/9 & 8k/9 \\
8\beta/9 & \beta/9
\end{pmatrix}.
```

At $`k=1`$ both column sums are below one for $`\beta<1`$. The dark-bright coherence multipliers have modulus at most one third at $`k=1`$, and the map erases coherences between the click and null subspaces. The eigenvalue $`k`$ therefore remains separated from the fast spectrum for sufficiently small $`\alpha`$ and $`\epsilon`$.

The second-order loss of the slow eigenvalue $`\lambda`$ can be read in the $`d,u`$ block. Divide the full map by $`k`$. The direct dark-population entry is $`1-3\epsilon^2+O(\epsilon^4)`$. Its first-order perturbation feeds $`Y=i(|u\rangle\langle d|-|d\rangle\langle u|)`$ with coefficient $`\epsilon`$. The unperturbed $`Y`$ multiplier is $`(1-2p)/3`$, and the reverse first-order coefficient is $`2(1-2p)\epsilon`$. No order-one or order-$`\epsilon`$ coupling through the click population contributes to the second-order eigenvalue. Eliminating $`Y`$ gives expansion (3).

```math
\frac{\lambda}{k}
=
1-
\left[3-\frac{2(1-2p)}{1-(1-2p)/3}\right]\epsilon^2
+O(p\epsilon^4)
=
1-\gamma+O(p\epsilon^4).
```

Uniformity of the remainder as $`p\to0`$ follows from an analytic factorization. The isolated eigenvalue is real analytic in the parameters. It is even in $`\epsilon`$ because conjugation by $`R`$ interchanges the sign labels. At $`\epsilon=0`$ it equals $`k`$ for every $`p`$. At $`p=0`$ it also equals $`k`$ for all small $`\epsilon`$. In that case the Hermitian involution $`U_+R`$ has an eigenvector inside the null subspace that agrees with $`d`$ at $`\epsilon=0`$. Its density operator is both a left and right eigenoperator of $`\mathcal M_0`$. After subtracting the quadratic term, the analytic remainder thus contains the factor $`p\epsilon^4`$.

Write $`h_n=A_p\lambda^n+g_n(p)`$, where $`g_n`$ comes from the fast spectrum. The same symmetries give $`A_p=1+O(\gamma)`$ and the fast remainder bound (4).

```math
|g_n(p)-g_n(0)|\le C\gamma r^n
\quad\text{for some }r<1.
```

At perfect alternation the normalized dark eigenoperator gives $`A_0=1`$. At $`\epsilon=0`$, applying the map to $`I`$ populates only the diagonal dark, bright and click blocks, on which the trace evolution is independent of $`p`$. The fast difference vanishes along both axes and is even in $`\epsilon`$. One can bound the analytic factor $`p\epsilon^2`$ uniformly in $`n`$ by writing the fast powers as a resolvent integral on a fixed circle of radius $`r<1`$ around the fast spectrum and applying Cauchy bounds.

Equations (1), (3) and (4) give the survival difference (5).

```math
\Pr_p(T>n)-\Pr_0(T>n)
=
\frac{A_p(k-\lambda)}{1-\alpha-\beta}\lambda^n
+O(\gamma r^n).
```

Summing (5) through the cutoff gives (2). The alternating baseline tends to $`2/(1-\beta)`$ by (1) and the stable bright spectrum. When $`\alpha/\gamma\to\infty`$, the slow geometric sum is bounded by a constant times $`\gamma/(\alpha+\gamma)`$ and the fast sum is $`O(\gamma)`$.

## Detector launches and charged attempts

Consider two calibrated possibilities with the same single-interval distribution, the same $`\alpha=O(\gamma)`$ and the same fixed $`\beta<1`$. One uses perfect alternation and one uses a specified defect rate $`p>0`$. Each launch prepares the detector state and independently initializes the clock in its stationary law. The observer receives only the sequence of reported bits indexed by attempt, with an optional cutoff. Clock signs, timestamps and elapsed time are outside this observation model. Those records can reveal the sequence directly.

With this detector record, fixed-confidence discrimination requires $`\Theta(\gamma^{-1})`$ independent launches and $`\Theta(\gamma^{-1})`$ total charged probes in expectation. A deterministic aggregate budget of the same order suffices for any fixed target error. Each attempted measurement counts, including every null.

For the lower bound, take successive differences in (5). The slow first-click mass difference has absolute sum $`O(\gamma)`$, because $`(1-\lambda)\lambda^{n-1}`$ sums to one. The fast part has absolute sum $`O(\gamma)`$ by (4). This gives total variation $`O(\gamma)`$ for one full first-click record, hence also for any censored record. Couple each independent pair of full records until they differ. The chance of any discrepancy is at most the per-launch total variation times the expected number of launches under perfect alternation. This gives a lower bound of order $`\gamma^{-1}`$ on the number of launches, also for adaptive choices of cutoffs and when to stop launching. Every launch uses at least one probe.

For the upper bound, use a per-launch cutoff $`N_0=\lceil C\log(1/\gamma)\rceil`$ for a sufficiently large fixed $`C`$. With perfect alternation the all-null event has probability $`O(r^{N_0})=o(\gamma)`$. With defects it has probability $`\gamma/(1-\beta)+o(\gamma)`$ by (5). Take a sufficiently large constant times $`\gamma^{-1}`$ independent launches and declare defects when any launch reaches the cutoff without a report. This achieves fixed confidence. Equation (1) bounds the mean attempted measurements per launch by $`3/(1-\alpha-\beta)`$ using early stopping on the first reported click. To enforce a deterministic aggregate budget, stop after a sufficiently large constant multiple of $`\gamma^{-1}`$ probes and account for this truncation in the error probability by Markov's inequality.

Measuring the full lifetime crossover in (2) uses a longer per-launch cutoff of order $`\gamma^{-1}`$. It still has bounded expected probe count per launch. In this regime (5) gives a second moment of order $`\gamma^{-1}`$ for the capped measurement count under defects. Thus $`O(\gamma^{-1})`$ independent launches also suffice to estimate the mean to fixed additive precision at fixed confidence.

[Finite Markov-map verifier](../verification/verify_detector_and_cost.py)
