# Project understanding map

The **11 background milestones** build the measurement record, the return observable, and the clock and spectral notions needed to compare timing laws. The **19 narrative milestones** use these ideas to derive the survival law, explain the examples, and connect the measured tail to the resources needed to observe it.

Start with the [monitoring bridge](MONITORING_BRIDGE.md) to locate the readings in Hamazaki, Mochizuki, Oshima, and Fuji and work through a two-level return. Use the scientific accounts for full statements and proofs.

| Route | Milestones | Understanding gained |
|---|---|---|
| Background | [M01–M05](#m01-unitary-evolution-between-probes) | Evolve a state, compose its misses, and count the first return. |
| Background | [M06–M11](#m06-a-clock-law-and-its-marginal) | Specify the clock law, identify a dark line, and state the complete comparison. |
| Narrative | [M12–M14](#m12-the-stationary-trace-identity) | Obtain a normalized return count from a survival trace and relate it to elapsed time. |
| Narrative | [M15–M19](#m15-leakage-from-a-resonant-dark-line) | Derive the coherent response to jitter and interpret its frequency dependence. |
| Narrative | [M20–M26](#m20-the-triangle-resonance) | Compare exact protection, quadratic leakage, and quartic leakage. |
| Narrative | [M27–M30](#m27-a-detector-with-imperfect-labels) | Cost the observed tail and synthesize the tested results and their scope. |

## Background and preliminaries

### M01 Unitary evolution between probes

**Central question.** What physically changes when a probe interval changes?

**Understanding target.** Trace the phase $`e^{-iE\tau}`$ acquired by an energy eigenstate in an interval $`\tau`$. Explain how two distinct energies can acquire equal phases at a particular interval.

**Prerequisites and role.** This starts the model with the unobserved step the probe will interrupt.

**Conceptual connection.** A phase coincidence relevant to a stroboscopic measurement can occur with a nondegenerate Hamiltonian.

**Sources.** [Clocked protocol](../science/model.md#first-return-with-a-stationary-clock) and [resonant examples](../science/examples.md).

### M02 A detector with two outcomes

**Central question.** What exactly does one probe ask?

**Understanding target.** Give the two projectors $`P,Q=I-P`$, their Born probabilities, and their state updates. Interpret $`P/r`$ as a normalized preparation in the monitored subspace.

**Prerequisites and role.** M01 supplies the state on which the first projective measurement acts.

**Conceptual connection.** A miss can retain a superposition over every state in the range of $`Q`$.

**Sources.** [Anchor §2.1](MONITORING_BRIDGE.md#where-to-read) and [detector model](../science/model.md).

### M03 The unnormalized branch

**Central question.** How can a state keep track of its own probability?

**Understanding target.** Use $`X\mapsto K_j X K_j^\dagger`$ for a miss. Identify the trace as the branch weight and division by that trace as the conditional normalization.

**Prerequisites and role.** M01–M02 combine into a single step suitable for repeated monitoring.

**Conceptual connection.** Composing unnormalized maps automatically multiplies conditional probabilities by the weights of the paths on which they are evaluated.

**Sources.** [Anchor §2.3 and notation bridge](MONITORING_BRIDGE.md#translate-the-record-into-a-first-return) and [model](../science/model.md).

### M04 The retained state after a miss

**Central question.** Which evolution determines the probability of three misses in a row?

**Understanding target.** Multiply the three miss operators in chronological order of action, then take the trace on the initial state. Explain what is retained after each intermediate miss.

**Prerequisites and role.** M03 extends one branch to the ordered measurement record.

**Conceptual connection.** The next probe acts on the branch state already shaped by the previous intervals and misses.

**Sources.** [Anchor §3.1](MONITORING_BRIDGE.md#where-to-read) and [record-to-return bridge](MONITORING_BRIDGE.md#translate-the-record-into-a-first-return).

### M05 The capped first return

**Central question.** What does an experiment with a fixed probe cap record?

**Understanding target.** Define $`T`$ as the attempt of the first click and show why the expectation of $`\min(T,N)`$ sums survival probabilities from zero through $`N-1`$.

**Prerequisites and role.** M04 gives those survival probabilities from the all-miss record.

**Conceptual connection.** A finite-probe mean measures the contribution of the rare tail only to the chosen cap.

**Sources.** [Two-level worked example](MONITORING_BRIDGE.md#a-two-level-return-you-can-calculate) and [return observable](../science/model.md#first-return-with-a-stationary-clock).

### M06 A clock law and its marginal

**Central question.** How can two clocks agree at each single probe and still differ?

**Understanding target.** Compare independent symmetric signs, a fixed alternating sequence with uniform random phase, and a stationary Markov sign process.

**Prerequisites and role.** M01 and M04 show where the interval sequence enters the ordered evolution.

**Conceptual connection.** All three clocks can give identical probabilities for the two possible intervals. A pair of consecutive intervals already distinguishes their laws.

**Sources.** [Clock assumptions](../science/model.md#first-return-with-a-stationary-clock) and [ring comparison](../science/examples.md#a-three-site-ring). The [plaquette comparison](../science/markov-plaquette.md#the-same-clock-with-a-different-preparation) makes the same-marginal comparison with the elapsed-time deadline.

### M07 Averaging over clock histories

**Central question.** At what point does the classical clock average enter a quantum return calculation?

**Understanding target.** Fix the clock history, compute the quantum all-miss probability, then average over histories. Explain stationarity as invariance under a shift of the whole history.

**Prerequisites and role.** M04–M06 join the record-specific quantum state to the classical random law.

**Conceptual connection.** An averaged one-step map can lose the dependence between the incoming branch state and the next interval.

**Sources.** [Model and clock law](../science/model.md#first-return-with-a-stationary-clock) and [repeated-measurement anchor](MONITORING_BRIDGE.md#where-to-read).

### M08 A dark line

**Central question.** How can an eigenstate remain invisible to every probe?

**Understanding target.** Identify a unit vector in the range of $`Q`$ that the resonant step maps to itself up to phase. Construct such a vector from two equal unitary phases with detector overlaps.

**Prerequisites and role.** M01–M04 supply phase coincidences, the detector, and the repeated miss operator.

**Conceptual connection.** The dark line can exist even when the experiment starts in the orthogonal detector subspace.

**Sources.** [One-dark-line setting](../science/spectral-law.md#one-isolated-dark-mode) and [ring resonance](../science/examples.md#a-three-site-ring).

### M09 A transient mode

**Central question.** How can an amplitude influence several probes and still disappear without new forcing?

**Understanding target.** Explain why a finite-dimensional block with spectral radius below one has exponentially decaying powers, allowing a prefactor.

**Prerequisites and role.** M08 separates the dark line from the other modes in the miss space.

**Conceptual connection.** The transient modes mediate memory of earlier intervals over several attempts.

**Sources.** [Dark and transient blocks](../science/spectral-law.md#one-isolated-dark-mode).

### M10 Frequency and serial correlation

**Central question.** How does a lag correlation encode structure hidden by a single-interval distribution?

**Understanding target.** Relate the second moment at lag $`\ell`$ to the Fourier coefficients of the jitter's spectral measure. Locate independent centered jitter and perfect alternation in frequency.

**Prerequisites and role.** M06–M07 define the clock and its stationary correlations.

**Conceptual connection.** A flat spectral measure and a mass at frequency $`\pi`$ can both have variance one.

**Sources.** [Frequency-domain response](../science/spectral-law.md#spectral-zeros-for-a-site-detector) and [binary clocks](../science/examples.md#a-three-site-ring).

### M11 The clocked recurrence protocol

**Central question.** What is held fixed when testing the effect of correlations?

**Understanding target.** State the Hamiltonian, preparation, two-outcome detector, stopping rule, interval law, jitter amplitude, and cap. Specify what is averaged and what is compared.

**Prerequisites and role.** M01–M10 combine into the complete operational question and the spectral vocabulary needed for the results.

**Conceptual connection.** Changing only serial order leaves the individual interval distribution, the apparatus, and the cost per realized interval available for matched comparison.

**Sources.** [Scientific model](../science/model.md) and [reading bridge](MONITORING_BRIDGE.md).

## Narrative and innovation

### M12 The stationary trace identity

**Central question.** Why can a survival probability from $`P/r`$ be written as the difference of two full-space traces?

**Understanding target.** Insert $`P=I-K_0K_0^\dagger`$ next to the oldest step and use stationarity to identify the averaged extended product.

**Prerequisites and role.** M03–M07 provide the outcome map, survival probability, and the clock shift that advances the argument.

**Conceptual connection.** Stationarity replaces the missing normalization term without requiring independent intervals.

**Sources.** [Stationary identity](../science/model.md#first-return-with-a-stationary-clock) and [anchor §3.1](MONITORING_BRIDGE.md#where-to-read).

### M13 Why a long-lived mode shifts the mean

**Central question.** How can the long-lived component of a full-space operator change a mean measured from the detector state?

**Understanding target.** Telescope the survival probabilities from M12 to obtain $`\mathbb E\min(T,N)=(D-a_N)/r`$, where $`a_N`$ is the averaged squared Frobenius norm of the full no-click product.

**Prerequisites and role.** M05 and M12 connect the counting identity to the operator trace.

**Conceptual connection.** The difference identity links the dark contribution to the mean even though the initial preparation has no population in the resonant dark line.

**Sources.** [Stationary trace and capped mean](../science/model.md#first-return-with-a-stationary-clock).

### M14 Elapsed time and probe count

**Central question.** What can an attempt-count result tell us about physical time?

**Understanding target.** Bound the difference between expected elapsed time and the nominal interval times expected probe count by the per-interval jitter bound times that expected probe count.

**Prerequisites and role.** M06, M11, and M13 fix bounded jitter, the stopping rule, and the uniform cap-mean bound.

**Conceptual connection.** Each realized interval is charged even when it ends in a click. An exact factorization into mean interval and mean attempt count would require an additional argument.

**Sources.** [Elapsed-time bound](../science/model.md#first-return-with-a-stationary-clock) and [experiment accounting](../science/detector-and-cost.md). The [plaquette time bracket](../science/markov-plaquette.md#what-the-clock-changes) bounds a fixed-confidence deadline using the shortest and longest realized gaps.

### M15 Leakage from a resonant dark line

**Central question.** Where does the first-order perturbation of the dark vector go?

**Understanding target.** Split $`H_cd`$, where $`H_c=H-\langle d|H|d\rangle I`$, into the detector part $`y`$ and transient part $`x`$. Identify their roles in current and later click amplitudes.

**Prerequisites and role.** M01 and M08–M09 supply the unitary perturbation and the splitting.

**Conceptual connection.** Centering removes a phase on the dark vector. The transient part contributes to physical interference at future probes.

**Sources.** [One-dark-line expansion](../science/spectral-law.md#one-isolated-dark-mode).

### M16 The coherent response to past jitter

**Central question.** Why can two errors on separate steps cancel at a later detector?

**Understanding target.** Explain the sum of the direct term $`\xi_j y`$ and past terms $`\xi_{j-\ell}LB^{\ell-1}x`$. Keep these terms as amplitudes until computing a squared norm.

**Prerequisites and role.** M09 and M15 supply the stable propagator, the injected amplitudes, and their readout coupling.

**Conceptual connection.** The same amplitude expansion contains positive and negative interference cross terms, which makes serial order observable.

**Sources.** [Coherent leakage filter](../science/spectral-law.md#uniform-reduction-to-the-dark-line).

### M17 The quadratic-scale limit

**Central question.** How does a one-step amplitude of order $`\epsilon`$ control a long experiment?

**Understanding target.** Describe the role of the uniformly attracting graph near the dark line, the product of conditional survival factors, and the fixed-law ergodic average. State the limit at $`N\epsilon^2\to s>0`$.

**Prerequisites and role.** M07, M09, M13, and M16 provide stationarity, contraction, the observable, and the leading amplitude.

**Conceptual connection.** Squaring amplitudes gives the leakage scale. The fixed clock law is used when replacing the time average by its expectation.

**Sources.** [Weak-jitter limit and proof](../science/spectral-law.md#uniform-reduction-to-the-dark-line).

### M18 Frequencies that cancel the leading response

**Central question.** Which jitter frequencies can remove the quadratic leakage term?

**Understanding target.** Interpret $`F(t)=y+tL(I-tB)^{-1}x`$ evaluated on the unit circle. Explain the role of the rank-one determinant formula and why real jitter must respect conjugate frequency pairs.

**Prerequisites and role.** M10, M16, and M17 connect correlation to the actual recurrence law.

**Conceptual connection.** A zero of the leading response is a statement about quadratic leakage. The finite-jitter dynamics can retain higher-order loss.

**Sources.** [Frequency zeros](../science/spectral-law.md#spectral-zeros-for-a-site-detector) and [four-level example](../science/examples.md#quartic-leakage).

### M19 The independent-clock baseline

**Central question.** What remains of the response for independent, centered durations?

**Understanding target.** Average out cross terms between different interval errors and use norm loss on the transient block to recover the white-jitter benchmark from $`x`$ and $`y`$.

**Prerequisites and role.** M06, M15, and M16 provide the independent law and its response components.

**Conceptual connection.** This benchmark fixes what information is lost when replacing a correlated clock by independent draws with the same variance.

**Sources.** [Independent-jitter limit](../science/spectral-law.md).

### M20 The triangle resonance

**Central question.** How does a three-site ring realize a mode that depends on clock ordering?

**Understanding target.** Use the energies $`(-\sqrt3,0,\sqrt3)`$, equal detector overlaps, and nominal time $`\pi/\sqrt3`$ to identify its one dark line and one transient no-click direction.

**Prerequisites and role.** M01, M08, and M15 provide the phase condition and its perturbative splitting.

**Conceptual connection.** The remaining transient direction gives the smallest ring in this comparison a place to retain coherent information from earlier steps.

**Sources.** [Three-site ring](../science/examples.md#a-three-site-ring).

### M21 Why alternation protects the triangle

**Central question.** How can every probe interval be perturbed while a dark line survives?

**Understanding target.** Follow a full period of the two alternating durations. Use the unitary revival and the two probe constraints to identify the surviving line.

**Prerequisites and role.** M04, M06, M08, and M20 supply ordered projections, the alternating law, and the triangle spectrum.

**Conceptual connection.** The surviving direction can rotate within the period. Protection applies to the whole monitored cycle.

**Sources.** [Alternating triangle](../science/examples.md#a-three-site-ring).

### M22 Same interval distribution, different return

**Central question.** Why do independent and alternating clocks produce different limiting means?

**Understanding target.** Compare the exact surviving line for alternation with the lifting of the resonance for independent nonzero jitter. Use the stationary identity to explain the means of two and three probes.

**Prerequisites and role.** M13, M19, and M21 bring the return observable, independent baseline, and protected schedule together.

**Conceptual connection.** An interval histogram gives no rule for reconstructing the correlations that determine these return means.

**Sources.** [Matched-marginal triangle comparison](../science/examples.md#a-three-site-ring).

### M23 The Markov sign clock

**Central question.** What continuous range of leakage can be obtained by changing the repeat probability?

**Understanding target.** Derive the lag correlation $`(2p-1)^\ell`$ when the next sign repeats with probability $`p`$, and use the triangle response to interpret $`\Gamma=9p/(1+p)`$.

**Prerequisites and role.** M06, M10, M16, and M20 supply the clock, lag representation, response, and ring.

**Conceptual connection.** The same two durations yield a one-parameter family of quadratic leakage coefficients when their transition law changes.

**Sources.** [Markov-clock response](../science/examples.md#a-three-site-ring).

### M24 The joint rare-repeat limit

**Central question.** How long should a trial run when both jitter and repeats are small?

**Understanding target.** Identify the leading eigenvalue of the finite sign-conditioned map and explain why $`1-\lambda\sim 9p\epsilon^2`$ controls the crossover uniformly as $`p,\epsilon\to0`$.

**Prerequisites and role.** M13, M17, M21, and M23 give the return identity, fixed-law limit, exact endpoint, and small-rate behavior.

**Conceptual connection.** The finite map supplies a joint limit when the clock law changes with the jitter amplitude.

**Sources.** [Rare-repeat crossover](../science/examples.md#rare-repeats). Compare the [additive plaquette scale](../science/markov-plaquette.md#what-the-clock-changes), where repeats open a gap at zero detuning and detuning opens a gap even in perfect alternation.

### M25 A notch with quartic leakage

**Central question.** Can a leading spectral zero coexist with a finite probability of eventual leakage?

**Understanding target.** Locate the two active clock frequencies and the two notches in the four-level example. Relate the determinant of the four readout vectors to the slow eigenvalue over one period and the cap scale $`\epsilon^{-4}`$.

**Prerequisites and role.** M13, M18, and M21 provide the return trace, the quadratic cancellation, and the periodic no-click picture.

**Conceptual connection.** The order of vanishing of an observability determinant can resolve leakage that the quadratic filter cannot detect.

**Sources.** [Quartic periodic example](../science/examples.md#quartic-leakage).

### M26 What dephasing removes

**Central question.** Where in the mechanism is coherent state retention needed?

**Understanding target.** Compare the triangle's projective miss with a miss followed by full dephasing in the site basis. Explain why the latter population map contracts uniformly near the resonance.

**Prerequisites and role.** M04, M16, and M20 identify the retained state, the interfering amplitudes, and the ring.

**Conceptual connection.** The matched population experiment removes the interference while imposing the same clock and detector placement.

**Sources.** [Dephased comparison](../science/examples.md).

### M27 A detector with imperfect labels

**Central question.** What changes when the outcome itself is measured projectively and its recorded label can be wrong?

**Understanding target.** Distinguish false clicks on the physical miss branch from missed clicks on the physical detection branch. Construct the recorded no-click outcome map by weighting the underlying branches. Explain why a false-click rate above the intrinsic leakage scale erases the limiting capped-mean contrast.

**Prerequisites and role.** M02–M04 and M24 define the outcome, its record, and the slow scale the noise can affect.

**Conceptual connection.** Equal error probabilities need not have equal dynamical effects because they act on different physical branches.

**Sources.** [Instrument model and detector tolerance](../science/detector-and-cost.md#sharp-false-click-scale-on-the-triangle) and [anchor §2.3](MONITORING_BRIDGE.md#where-to-read).

### M28 From tail probability to resource cost

**Central question.** How many independent shots are needed to learn about a long-lived component?

**Understanding target.** Separate the maximum probes in one shot, its expected probes and elapsed time, and the number of fresh shots needed to see the rare tail. Use a logarithmic cap to discriminate the two detector records and a reciprocal-rate cap to measure the lifetime crossover. Explain why fresh shots and expected total probes scale inversely with the slow rate.

**Prerequisites and role.** M05, M14, M24, and M27 establish the cap, per-shot accounting, slow decay, and detector instrument.

**Conceptual connection.** A low expected cost per shot can coexist with a long cap and a large number of shots required for discrimination.

**Sources.** [Probe and shot accounting](../science/detector-and-cost.md#detector-launches-and-charged-attempts) and [anchor §3.3.1](MONITORING_BRIDGE.md#where-to-read).

### M29 Finite verification and theorem scope

**Central question.** What can finite computations confirm about this recurrence problem?

**Understanding target.** Identify how to reproduce the trace, transfer, finite-map, and periodic checks. Distinguish verified finite examples from the limit arguments, including the single-dark-line and detector-instrument assumptions.

**Prerequisites and role.** M12, M17–M18, and M22–M28 contain the statements the checks examine.

**Conceptual connection.** A spectral slope observed at several jitter amplitudes is evidence about the model calculation. The theorem explains the limiting coefficient and its domain.

**Sources.** [Reproduction](../verification/README.md) and [scientific entry point](../science/README.md) and [related work](../references/related-work.md).

### M30 The complete recurrence mechanism

**Central question.** What information about a clock is needed to predict a monitored resonant return?

**Understanding target.** Explain the chain from a stationary clock and a retained miss state to spectral leakage and the capped mean. Compare the exact alternating triangle, its rare-repeat crossover, and the quartically leaking four-level schedule, with their separate scopes and costs.

**Prerequisites and role.** M11–M29 connect the model, proofs, examples, and measurement accounting into the whole scientific claim.

**Conceptual connection.** The clock law drives coherent no-click memory, while the capped return record supplies an observable for that response.

**Sources.** [Scientific overview](../README.md), [spectral response](../science/spectral-law.md), [examples](../science/examples.md), and [detector and cost](../science/detector-and-cost.md).
