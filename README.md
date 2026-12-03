# Quantum Recurrence Clock Correlations

Can the order of the probe intervals change a quantum return when their distribution stays fixed? On a three-site ring, independent jitter lifts a dark mode and gives a mean first return of three probes. Alternating the same intervals preserves a dark mode and gives two.

## Principal results

| Clock and system | First-return behavior |
| --- | --- |
| Bounded stationary ergodic jitter, one isolated dark mode | The quadratic leakage rate is a spectral average of a filter computed from the bright no-click dynamics. |
| Three-site ring with two equally likely intervals | Independent jitter has a quadratic rate. Perfect alternation has exact protection. Rare repeats of probability $`p`$ give a crossover on the scale $`N\asymp1/(p\epsilon^2)`$. |
| Four levels, four-period clock | A spectral zero suppresses quadratic leakage. With $`N\epsilon^4\to s`$, the capped mean tends to $`4-e^{-s/2}`$. Independent intervals with the same distribution give quadratic leakage. |
| Three-site ring with independent report errors | False-click probability of order $`p\epsilon^2`$ preserves a finite crossover contrast. A fixed missed-click rate changes the scale of the mean. |

Here $`\epsilon`$ is the jitter amplitude and $`N`$ is the maximum number of probes per shot. Every shot contributes through its click or its cap. The theory retains the coherent state left after a missed detection.

## Sister result

[Quantum-First-Detection-Cadence](https://github.com/GoGoKo699/Quantum-First-Detection-Cadence) uses the same stationary two-gap Markov law to study a different observable. Its four-probe plaquette starts from an unknown state and has a fixed-confidence elapsed-time deadline that scales as $`q/(p+\epsilon^2)`$ near resonance. An IID clock with the same gap distribution has a deadline of order $`q`$. The [clock comparison](science/markov-plaquette.md) explains how this additive crossover and the triangle's product crossover arise.

## Run or read the experiment

Prepare the detector site, start the clock in a uniformly random sign, and evolve the ring between probes. After a miss, keep the undetected state and update the clock sign by the chosen repeat probability. Stop at the first reported detection or the cap. Reinitialize the state and clock for the next shot. The slow return can be studied by varying the order of just two calibrated interval settings. On a gate-based emulator the same protocol can use a three-dimensional register, fixed basis changes, interval-dependent diagonal phases, and a repeated binary site measurement. The model assumes exact unitary steps and projective site measurements, with report-bit errors treated separately.

- [Scientific account](science/README.md) covers the exact cap identity, the leakage filter, the finite examples, and detector errors.
- [Learning milestones](learning/MILESTONES.md) and the [monitoring bridge](learning/MONITORING_BRIDGE.md) lead from quantum instruments to the recurrence proofs.
- [Reproduce the calculations](verification/README.md) with the finite-matrix verifier and symbolic determinant check.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
