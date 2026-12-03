# Clock schedules on a ring and four levels

[Science overview](README.md) · [Spectral law](spectral-law.md) · [Detector errors and sampling cost](detector-and-cost.md)

## A three-site ring

Use unit hopping with a total phase of $`\pi/2`$ around the ring. Its energy levels are $`(-\sqrt3,0,\sqrt3)`$. Launch at a single detector site. Its squared overlaps with the three energy eigenvectors are each $`1/3`$. At $`\tau_0=\pi/\sqrt3`$, the outer energies have the same phase. In this ordered energy basis set

```math
v=(1,1,1)/\sqrt3,\quad
d=(1,0,-1)/\sqrt2,\quad
u=(1,-2,1)/\sqrt6.
```

The two no-click coordinates are $`d,u`$. In the phase convention of the [spectral law](spectral-law.md), the bright compression is $`B=-1/3`$, the readout is $`L=2\sqrt2/3`$, and the perturbation coordinates are $`x=-1`$, $`y=-\sqrt2`$. The filter has squared magnitude

```math
|F(e^{-i\omega})|^2=\frac{18(1+\cos\omega)}{5+3\cos\omega}.
```

Thus any stationary unit-variance jitter has a quadratic rate between zero and $`9/2`$. The spectral weight vanishes at the alternating harmonic $`\omega=\pi`$.

Let the clock choose intervals $`\tau_0\pm\epsilon`$ with equal stationary weights. Between attempts, repeat the previous sign with probability $`p`$ and switch otherwise. The lag-$`\ell`$ correlation is $`(2p-1)^\ell`$. Summing the geometric series for $`B=-1/3`$ gives

```math
\Gamma=3+2\sum_{\ell\ge1}(2p-1)^\ell(-1/3)^{\ell-1}
=\frac{9p}{1+p}.
```

Independent signs have $`p=1/2`$ and $`\Gamma=3`$. Alternating signs have $`p=0`$ and zero rate. The two clocks have identical one-interval distributions.

For every fixed $`p>0`$ and sufficiently small nonzero $`\epsilon`$, the eventual mean is three. Each fixed interval has three distinct eigenphases with nonzero detector overlaps. Its no-click compression therefore has spectral radius strictly below one. A sufficiently long run of either identical interval reduces its norm by a factor bounded strictly below one. Given the past, the probability that the next block holds its first sign for the rest of the block has a positive lower bound. The expected survival trace then vanishes geometrically in the number of blocks, and the [stationary identity](model.md) gives three. A perfectly alternating clock has an exact rotating dark line and an eventual mean of two, as the finite calculation below shows.

In a matched model that dephases completely in the site basis after each miss, the no-click population update at $`\epsilon=0`$ has column sums $`5/9`$. By continuity it contracts uniformly for small jitter at either sign. Preserving coherence between the two undetected sites is essential to the slow mode in this ring.

## Rare repeats

The spectral theorem keeps the clock law fixed. The following finite-dimensional reduction permits the repeat probability and jitter amplitude to vanish together.

In the no-click basis above let $`A`$ be the compression of $`U_+=e^{-iH(\tau_0+\epsilon)}`$ and $`J=\mathrm{diag}(-1,1)`$. Then the minus-step compression is $`JAJ=A^\dagger`$. Stationarity makes the first-step sign uniform, with no-click density proportional to $`I_Q`$ for the survival trace. At each next step, conjugate the sign-resolved state for the minus sign by $`J`$ to identify it with the plus state. Consequently the trace $`a_N`$ is the trace of

```math
\mathcal M_p^{N-1}(I_Q),\qquad
\mathcal M_p(X)=pAXA^\dagger+(1-p)AJXJA^\dagger .
```

At $`p=0`$, $`C=AJ`$ is Hermitian with eigenvalues 1 and

```math
b=\frac{2\cos(\sqrt3\epsilon)-1}{3}.
```

These follow by multiplying the energy-diagonal free step in the $`d,u`$ basis. Equivalently the plus and minus free steps are inverses and one line escapes both probes per period. Then $`a_N=1+b^{2(N-1)}`$ and the exact capped mean is $`2-b^{2(N-1)}`$ at positive integer $`N`$.

The eigenvalue $`\lambda`$ of $`\mathcal M_p`$ near 1 is simple and analytic in a neighborhood of the origin, separated uniformly from the other eigenvalues. It equals 1 on both axes and is even in $`\epsilon`$ since conjugation by $`J`$ exchanges the two signs. On $`p=0`$, let $`w`$ be the normalized eigenvector of $`C`$ at 1. The derivative with respect to $`p`$ is

```math
\partial_p\lambda=|\langle w|A|w\rangle|^2-1
=|\langle w|J|w\rangle|^2-1.
```

The ratio of its squared bright and dark components is $`3\tan^2(\sqrt3\epsilon/2)`$. It follows that

```math
1-\lambda=p\epsilon^2\bigl[9+O(p+\epsilon^2)\bigr].
```

The trace of the leading spectral projection applied to $`I_Q`$ tends to 1. The remaining terms have a uniform geometric bound by a contour strictly inside the unit circle. Therefore for any joint limit with $`p>0`$, $`p\to0`$, $`\epsilon\to0`$, and $`Np\epsilon^2\to s>0`$,

```math
\mathbb E\min(T,N)\longrightarrow 3-e^{-9s}.
```

## Quartic leakage

Take $`H=\mathrm{diag}(0,4,1,3)`$, detector $`v=(1,1,1,1)/2`$ and $`\tau_0=\pi/2`$. Use the repeated jitter offsets $`(1,0,-1,0)`$ with a uniformly sampled initial phase. They have only the two frequencies $`\pm\pi/2`$. The bright quasienergy gaps provide both spectral zeros, suppressing the quadratic term. Independent draws with the same one-interval law have variance $`1/2`$ and rate $`\Gamma=2`$.

The four intervals sum to $`2\pi`$, giving exact free revival. Let $`t_j`$ be their cumulative times, $`v_j=e^{iHt_j}v`$, and $`Q_j=I-|v_j\rangle\langle v_j|`$. The four-miss operator is $`G=Q_4Q_3Q_2Q_1`$ in the interaction picture. If $`V`$ has columns $`v_j`$, then $`I-G=VLV^\dagger`$ for a unit lower triangular $`L`$. In fact

```math
I-G=\sum_{j=1}^4 (I-Q_j)Q_{j-1}\cdots Q_1,
```

and the resulting rows equal $`\langle v_j|`$ plus linear combinations of earlier rows. Hence $`\det(I-G)=|\det V|^2`$.

With $`z=e^{-i\epsilon}`$, expanding the determinant of the free-amplitude matrix $`2V^\dagger`$ gives $`2z(z-1)^2(z+1)^2(z^2+1)`$, and $`\det(I-G)=\epsilon^4[1+O(\epsilon^2)]`$. At zero jitter the two strictly contracting bright eigenvalues $`b_1,b_2`$ of the one-step no-click compression are the roots of $`b^2-b/2+1/2`$. Alongside the dark eigenvalue 1, the cycle has eigenvalues $`0,b_1^4,b_2^4`$. Since $`(1-b_1^4)(1-b_2^4)=1`$, the eigenvalue near 1 obeys

```math
1-|\lambda_G|^2=2\epsilon^4[1+O(|\epsilon|)] .
```

Cyclic shifts of the schedule preserve the cycle spectrum by cyclic multiplication of the no-click steps. For every initial phase, the slow spectral projection approaches $`|d\rangle\langle d|`$ with $`d=(1,-1,0,0)/\sqrt2`$. An incomplete cycle acts as a norm-preserving map on that vector at zero jitter. The resulting limit at $`N\epsilon^4\to s>0`$ is

```math
\mathbb E\min(T,N)\longrightarrow 4-e^{-s/2}.
```

This example gives a finite lifetime at the spectral zero, with a quartic rather than quadratic leakage rate.
