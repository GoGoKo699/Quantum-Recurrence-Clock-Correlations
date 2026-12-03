# First return with a stationary clock

[Science overview](README.md) · [Spectral law](spectral-law.md) · [Ring and four-level examples](examples.md)

Let $`H`$ act on a space of dimension $`D`$, and set $`\hbar=1`$. A detector measures the fixed projector $`P`$ of rank $`r`$ after each free evolution, with $`Q=I-P`$ on a miss. The initial state is $`P/r`$. The clock draws a stationary sequence of positive intervals before the shot, independently of preparation. The apparatus uses that sequence without adapting the intervals to the detector record. Stop on the first click and count its attempt as $`T`$. No reset or feedback takes place within a shot.

For a cap of $`N`$ attempts, a shot with no click by the cap contributes $`N`$ to the mean. Let $`K_j=Qe^{-iH\tau_j}`$, $`M_n=K_n\cdots K_1`$, and $`a_n=\mathbb{E}\|M_n\|_{\mathrm F}^2`$, with $`a_0=D`$. Expectation includes the clock. Then

```math
\Pr(T>n)=\frac{a_n-a_{n+1}}{r},
\qquad
\mathbb E\min(T,N)=\frac{D-a_N}{r}.
```

To prove the first identity, put $`P=I-K_0K_0^\dagger`$ into the survival probability $`\mathbb E\,\mathrm{tr}(M_n P M_n^\dagger)/r`$. The extra term is the Frobenius norm squared of the product with the preceding step included. Stationarity identifies its expectation with $`a_{n+1}`$. Summing the resulting difference proves the second identity. This holds for any stationary sequence of unitaries on the same space. Ergodicity is unnecessary for this identity. For a particular clock realization, the two products correspond to different time origins and need not telescope.

Since $`a_n`$ is bounded and decreasing, the eventual mean is at most $`D/r`$ and detection occurs almost surely from $`P/r`$. Dark modes affect the capped and eventual mean through the trace deficit. A different launch can have a nonzero probability of never returning.

If the intervals have the form $`\tau_j=\tau_0+\epsilon\xi_j`$ with $`|\xi_j|\le M`$, each included interval differs from $`\tau_0`$ by at most $`|\epsilon|M`$. The expected capped elapsed time differs from $`\tau_0\mathbb E\min(T,N)`$ by at most $`|\epsilon|MD/r`$. This comparison charges all intervals through the click or cap and allows correlation between the stopping rule and the clock.
