# Same gap distribution, different detection deadlines

[Scientific account](README.md) · [Three-site return](examples.md#rare-repeats) · [Plaquette proof and verifier](https://github.com/GoGoKo699/Quantum-First-Detection-Cadence/blob/main/science/markov-clock.md)

In the [three-site return experiment](examples.md#a-three-site-ring), the particle starts at the detector. The observable is the mean first-return attempt capped at $`N`$. With stationary Markov signs the leading gap is $`1-\lambda\sim 9p\epsilon^2`$ as the repeat probability $`p`$ and jitter amplitude $`\epsilon`$ go to zero. At zero jitter the two intervals coincide. At zero repeat probability their alternating unitary evolution is an exact revival for every jitter amplitude in the model. The dark line is protected on both axes.

## The same clock with a different preparation

[Quantum-First-Detection-Cadence](https://github.com/GoGoKo699/Quantum-First-Detection-Cadence) supplies the anisotropic $`4\times4`$ torus and its four local site probes. The joint result uses this repository's stationary two-gap Markov law and the ordered no-click description. The two settings each have stationary probability one half. The next setting repeats the current one with probability $`p`$ and switches with probability $`1-p`$. IID draws with the same gap distribution are exactly $`p=1/2`$.

The torus starts in an arbitrary state fixed before the clock is sampled, and the observable is the earliest elapsed time by which every input is detected with the chosen probability. For a clock history, let $`M(T)`$ be the product of all no-click operators at probe times through $`T`$. Averaging the survival effect before taking its largest eigenvalue gives

```math
S(T)=\lambda_{\max}\!\left(\mathbb E[M(T)^\dagger M(T)]\right).
```

The state preparation $`P/r`$ is essential to the [stationary return identity](model.md). The torus deadline instead uses the operator effect above. To propagate it one may retain one unnormalized branch for each current clock setting. The Markov probabilities mix these two branches after applying their corresponding no-click operators. This retains the dependence between the state entering a burst and the clock's next choice.

## What the clock changes

Set $`\delta=1/q`$ with positive $`q\equiv 2\pmod{11}`$. The two burst-start gaps are $`a=4\pi q/11`$ and $`b=7\pi q/11+\epsilon`$. The burst tests $`(0,0),(0,1),(1,0),(1,1)`$ at offsets $`0,1/16,1/8,3/16`$, respectively. Perfect alternation at zero detuning leaves an eight-dimensional dark space for either fixed starting phase, with a four-dimensional intersection invisible for both.

A repeated gap changes the ordered sequence of these two different durations even at $`\epsilon=0`$. On the resonant dark sector the two repeat operators are adjoint compressions of a separated-phase unitary. Their averaged effect is strictly contractive at first order in $`p`$. Detuning the longer gap breaks the two-gap revival even at $`p=0`$. It moves every dark direction into the lossy complement at first order in $`\epsilon`$, producing a quadratic probability loss. The [joint proof](https://github.com/GoGoKo699/Quantum-First-Detection-Cadence/blob/main/science/markov-clock.md) controls these effects together.

For every fixed confidence strictly between zero and one, the elapsed deadline is $`\Theta(q/(p+\epsilon^2))`$ uniformly near the origin over the stated $`q`$ sequence, with an infinite deadline at $`p=\epsilon=0`$. The matched IID clock takes $`\Theta(q)`$ time. Each complete gap costs between $`\min(a,b)`$ and $`\max(a,b)`$, both of order $`q`$ in this regime. This bounds the deadline in physical time even when the current branch state and clock label are correlated.
