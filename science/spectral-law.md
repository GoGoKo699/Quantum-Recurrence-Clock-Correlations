# The leakage spectrum of a resonant dark mode

[Science overview](README.md) · [Stationary return identity](model.md) · [Examples](examples.md)

## One isolated dark mode

Write $`U_0=e^{-iH\tau_0}`$. Assume that its compression to the no-click space has exactly one unit-modulus eigenmode, a unit vector $`d`$ with $`U_0d=zd`$ and $`Pd=0`$. Let $`R=Q-|d\rangle\langle d|`$ and center the Hamiltonian by
$`H_c=H-\langle d|H|d\rangle I`$. The operators and vectors that enter the rate are

```math
B=z^{-1}RU_0R,\qquad L=z^{-1}PU_0R,\qquad
x=RH_cd,\qquad y=PH_cd .
```

The bright compression $`B`$ has spectral radius strictly below one. Let the intervals be $`\tau_j=\tau_0+\epsilon\xi_j`$ with a bounded, stationary, ergodic, real clock sequence of fixed law. For fixed $`s>0`$, as $`\epsilon\to0`$ and $`N=\lfloor s/\epsilon^2\rfloor`$,

```math
\mathbb E\min(T,N)\longrightarrow
\frac{D-e^{-s\Gamma}}{r},\qquad
\Gamma=\mathbb E\left\|\xi_0y+\sum_{\ell\ge1}\xi_{-\ell}LB^{\ell-1}x\right\|^2.
```

All intervals have the same one-time law by stationarity. Their ordering changes the cross terms in this squared amplitude. The detector receives a direct amplitude and amplitudes that spend one or more prior steps in the bright no-click space.

## Uniform reduction to the dark line

Remove the scalar phase $`z e^{-i\epsilon\xi_j\langle d|H|d\rangle}`$ from the unitary in each step. In the decomposition of the no-click space into $`d`$ and $`R`$, write the resulting compression as

```math
A_j=\begin{pmatrix}a_j&b_j\\c_j&D_j\end{pmatrix}.
```

Here $`a_j=1+O(\epsilon^2)`$, $`b_j=O(\epsilon)`$, and $`D_j=B+O(\epsilon)`$ uniformly. Since $`U_0/z`$ commutes with $`H_c`$ and fixes $`H_cd`$, one has $`c_j=-i\epsilon\xi_jx+O(\epsilon^2)`$. Choose a norm on the bright space in which $`\|B\|<1`$. The map

```math
\beta_{j-1}\longmapsto \beta_j
=\frac{c_j+D_j\beta_{j-1}}{a_j+b_j\beta_{j-1}}
```

is uniformly contractive on an invariant ball of radius $`C|\epsilon|`$ for small enough $`|\epsilon|`$ and fixed sufficiently large $`C`$. Iterating from the remote past gives a unique stationary invariant line spanned by $`d+\beta_j`$. Substituting the first-order blocks and summing the uniform contraction yields

```math
\beta_{j-1}=-i\epsilon\sum_{\ell\ge1}\xi_{j-\ell}B^{\ell-1}x+O(\epsilon^2).
```

For a normalized vector on this line, the probability lost in step $`j`$ is

```math
\epsilon^2\left\|\xi_jy+\sum_{\ell\ge1}\xi_{j-\ell}LB^{\ell-1}x\right\|^2
+O(|\epsilon|^3).
```

The loss is measured by the detector amplitude. The line norm squared after $`N`$ steps is the product of the successive survival factors. The log expansion and the ergodic average give the limit $`e^{-s\Gamma}`$ almost surely.

To pass from this line to the full product, use coordinates $`q`$ along $`d`$ and $`w`$ along $`R`$, with bright component $`\beta_jq+w`$. The recursions are upper triangular, with dark multiplier $`a_j+b_j\beta_{j-1}`$, off-diagonal $`b_j`$, and complementary block $`D_j-\beta_j b_j`$. The latter contracts geometrically. The off-diagonal contribution is bounded by a convergent geometric series times $`O(|\epsilon|)`$ on a fixed $`s`$ interval. The first full-space step has dark row $`\langle d|+O(|\epsilon|)`$ after removing the scalar phase. Normalizing graph vectors changes the endpoints by $`1+O(\epsilon^2)`$. Thus $`\|M_N\|_{\mathrm F}^2`$ differs from the line survival product by $`O_s(|\epsilon|)+O_s(\rho^N)`$ for a fixed $`\rho<1`$. Bounded convergence and the [stationary identity](model.md) complete the proof.

## Spectral zeros for a site detector

Let $`\mu`$ be the spectral measure with Fourier coefficients $`\mathbb E[\xi_j\xi_{j-\ell}]`$, including a zero-frequency atom if the clock has a nonzero mean. The leakage rate is the spectral average of the squared norm of

```math
F(t)=y+tL(I-tB)^{-1}x,\qquad t=e^{-i\omega}.
```

For rank-one $`P=|v\rangle\langle v|`$, take the scalar readout and write $`y=\nu v`$. The unitary $`U_C=U_0/z`$ on $`d^\perp`$ has blocks $`\begin{pmatrix}a&L\\c&B\end{pmatrix}`$ in coordinates $`v,R`$, with $`L`$ now scalar-valued. It fixes $`H_cd=x+\nu v`$, so $`(I-B)x=c\nu`$ and $`Lx=(1-a)\nu`$. The Schur complement then gives

```math
(1-t)F(t)=\nu\,\frac{\det(I-tU_C)}{\det(I-tB)}.
```

For example, substituting $`(I-B)x=c\nu`$ into the left side yields $`\nu[1-ta-t^2L(I-tB)^{-1}c]`$, the block Schur complement. This algebra is the familiar fixed-unitary [first-return resolvent](../references/related-work.md). Its role here is to locate zeros in a correlated-jitter leakage rate.

If $`\nu=0`$, then $`x=0`$ and $`d`$ is dark for every interval. Otherwise the bright phase 1 is simple. An eigenspace of dimension greater than one at any phase of $`U_C`$ would contain a vector orthogonal to the detector, contradicting the unique dark line. The factor $`1-t`$ cancels, and the remaining bright quasienergy gaps give exact zeros on the unit circle. The spectral measure of a real clock is symmetric. A non-real zero suppresses real monochromatic jitter only if its conjugate is a zero too.

For unit-variance centered independent jitter, unitarity gives $`\sum_{k\ge0}\|LB^kx\|^2=\|x\|^2`$, hence $`\Gamma=\|H_cd\|^2`$. A fixed detuning uses only the zero-frequency weight. For a collision of two levels with energy difference $`\Delta`$ and detector weights $`w_1,w_2`$, put $`w=w_1+w_2`$. The normalized bright vector at phase 1 has detector weight $`w`$, so $`\lim_{t\to1}(1-t)\langle v|(I-tU_C)^{-1}|v\rangle=w`$. The same Schur complement gives $`F(1)=\nu/w`$. The dark vector orthogonal to the detector has $`|\nu|^2=\Delta^2 w_1w_2/w`$, giving the fixed-detuning coefficient $`\Gamma=\Delta^2 w_1w_2/w^3`$. This is the deterministic broadening endpoint described in [related work](../references/related-work.md).

The theorem has a fixed clock law and a single dark mode. The examples treat joint and quartic limits where a vanishing rate requires a separate argument.
