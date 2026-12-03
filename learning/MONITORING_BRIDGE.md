# From measurement records to clock-correlated recurrence

A particle starts at the monitored site of a three-site ring. After a prescribed interval, a detector asks whether the particle has returned. On a miss the apparatus leaves the particle in a superposition over the other sites, and the next probe acts on that state. The project asks how serial dependence changes the first-click statistics at a fixed single-interval distribution.

The educational anchor is **Ryusuke Hamazaki, Ken Mochizuki, Hisanori Oshima, and Yohei Fuji, *An Introduction to Monitored Quantum Systems and Quantum Trajectories: Spectrum, Typicality, and Phases***, *Progress of Theoretical and Experimental Physics* **2026**(5), 052A01. Use the published version dated 20 March 2026. The open version of the same reading is arXiv:2512.19922v2. [Publisher article](https://doi.org/10.1093/ptep/ptag055) · [Open version v2](https://arxiv.org/pdf/2512.19922v2)

## Where to read

| Section of the anchor | What to read for | Project milestones |
|---|---|---|
| **2.1, Projective measurement** | The Born probability and the state update associated with a projector, including a projector onto a multidimensional subspace. | [M02–M04](MILESTONES.md#m02-a-detector-with-two-outcomes) |
| **2.3, CP-instrument and CPTP map**, Eqs. (25)–(27) | The unnormalized outcome map and its trace. Follow how normalized states and probabilities are recovered, and how outcome maps sum to a trace-preserving map. | [M03–M05](MILESTONES.md#m03-the-unnormalized-branch) and [M27](MILESTONES.md#m27-a-detector-with-imperfect-labels) |
| **3.1, Repeated measurements**, Eqs. (53)–(57) | Composition along a discrete record, its probability, and the conditional trajectory. | [M04–M07](MILESTONES.md#m04-the-retained-state-after-a-miss) and [M12–M13](MILESTONES.md#m12-the-stationary-trace-identity) |
| **3.3.1, Nonlinear observables and postselection cost** | The distinction between the probability of obtaining a record and costs incurred to sample it. First-click tests here count every shot and charge all elapsed probe intervals. | [M28](MILESTONES.md#m28-from-tail-probability-to-resource-cost) |

Sections 2.1 and 3.1 are the shortest path into the model. The project uses discrete probes with an external clock. Its separate ingredients are the stationary trace identity, the coherent response to past interval errors, and the perturbation analysis of the periodic and Markov clock examples. The [30-milestone map](MILESTONES.md) connects those arguments.

## Translate the record into a first return

| Anchor concept | Project notation | Operational meaning |
|---|---|---|
| Initial state $`\hat\rho_0`$ | $`\rho_0=P/r`$ | Prepare uniformly on the rank-$`r`$ detector subspace. |
| Projective outcomes $`\hat P_\eta`$ | $`P,Q=I-P`$ | Click or miss after one interval. |
| Outcome map $`\mathcal E_b`$ | $`X\mapsto K_jXK_j^\dagger`$ on a miss, with $`K_j=Qe^{-iH\tau_j}`$ | The interval unitary comes before the projective outcome. |
| Probability of a record $`\boldsymbol b`$ | $`\Pr(T>n\mid\tau_1,\ldots,\tau_n)`$ for $`\boldsymbol b=(0,\ldots,0)`$ | The trace after $`n`$ composed miss maps is the probability that the experiment has not stopped. |
| Trajectory average | $`\mathbb E\lVert K_n\cdots K_1\rVert_F^2`$ | The expectation here is over the externally prescribed clock. The Frobenius norm expression sums squared amplitudes over an orthonormal input basis. |

For a fixed clock history put $`M_n=K_n\cdots K_1`$. Applying the anchor's unnormalized updates yields

```math
\Pr(T>n\mid\tau_1,\ldots,\tau_n)
=\mathrm{Tr}(M_n\rho_0 M_n^\dagger)
=\frac{\lVert M_nP\rVert_F^2}{r}.
```

The trace already includes the probability of every earlier miss. A normalized post-miss state is useful for propagating a realized branch. The unnormalized expression also keeps the branch weight needed to average over different clock histories.

## A two-level return you can calculate

Take basis states $`\lvert 0\rangle,\lvert 1\rangle`$, detector $`P=\lvert 0\rangle\langle 0\rvert`$, and Hamiltonian $`H=\lvert 0\rangle\langle 1\rvert+\lvert 1\rangle\langle 0\rvert`$. Prepare $`\lvert 0\rangle`$ and use positive intervals $`\pi+\theta`$ or $`\pi-\theta`$, with $`0<\theta<\pi/2`$. The probability of a first miss is $`\sin^2\theta`$. After any miss the state is $`\lvert 1\rangle`$ up to phase, and the next probe misses with probability $`\cos^2\theta`$. Hence for either ordering,

```math
\Pr(T>n)=\sin^2\theta\,\cos^{2(n-1)}\theta\quad(n\ge 1),
\qquad
\mathbb E\min(T,N)=2-\cos^{2(N-1)}\theta\quad(N\ge 1).
```

At fixed $`N`$ the capped mean tends to one as $`\theta\to0`$. At fixed nonzero $`\theta`$ it tends to two as $`N\to\infty`$. Rare first misses receive large weight when the experiment allows long shots. In a one-dimensional miss space, the conditioned state is the same after every miss. In this example the one-step survival probability is also independent of the sign. The project's ring has a two-dimensional miss space, where those amplitudes can interfere.

## Follow the new steps

1. Fix the detector and average the all-miss record over a stationary clock. The identity $`P=I-K_0K_0^\dagger`$ brings the missing normalization term into a trace telescoping sum. This ties the capped first-return mean to the residual no-click survival.
2. At resonance, retain the dark line and the transient amplitudes it sends into the rest of the miss space. A later probe sees the coherent sum of its current jitter response and those earlier amplitudes. The jitter spectrum weights the squared response.
3. Use the three-site ring to test what a fixed interval distribution permits. Alternation gives an exact surviving mode, while independent signs lift it for small nonzero jitter. In a four-level periodic example the leading response cancels and the remaining leakage starts at fourth order.
4. Compare a single run's cap, the average number of probes actually used, and the number of fresh shots required to observe a rare tail. A readout model specifies which physical outcome occurred and which label the apparatus reports.

5. In the [plaquette comparison](../science/markov-plaquette.md), use §§2.1 and 2.3 to compose four site tests into one miss operation. Apply §3.1 separately for each outgoing gap, then average over the Markov transitions. Use [M07](MILESTONES.md#m07-averaging-over-clock-histories), [M14](MILESTONES.md#m14-elapsed-time-and-probe-count), and [M24](MILESTONES.md#m24-the-joint-rare-repeat-limit) to compare the preparation, resource, and two-parameter limit with the triangle.

The [project map](MILESTONES.md) links each step to the corresponding derivation. Read it alongside the selected sections when moving from measurement theory to the recurrence result.
