"""Verify the reported-click model and timing discrimination on the triangle."""

import numpy as np


ENERGIES = np.array([-np.sqrt(3), 0, np.sqrt(3)])
REFERENCE_INTERVAL = np.pi / np.sqrt(3)
DETECTOR = np.ones(3) / np.sqrt(3)
CLICK = np.outer(DETECTOR, DETECTOR)
IDENTITY = np.eye(3)
NULL = IDENTITY - CLICK
REFLECTION = IDENTITY[::-1]
TRACE = IDENTITY.reshape(-1)


def vectorize(operator):
    """Stack the columns of an operator."""
    return operator.reshape(-1, order="F")


def conjugation(operator):
    """Return the matrix of X -> operator X operator†."""
    return np.kron(operator.conj(), operator)


def interval_unitary(jitter):
    """Propagate the flux-pi/2 triangle at one offset interval."""
    return np.diag(np.exp(-1j * ENERGIES * (REFERENCE_INTERVAL + jitter)))


def reported_null_map(jitter, false_click, missed_click):
    """Include both true outcomes that can be reported as null."""
    pulse = interval_unitary(jitter)
    return (1 - false_click) * conjugation(NULL @ pulse) + missed_click * conjugation(
        CLICK @ pulse
    )


def averaged_map(jitter, repeat, false_click, missed_click):
    """Reduce the stationary two-sign clock using sign reflection."""
    step = reported_null_map(jitter, false_click, missed_click)
    return repeat * step + (1 - repeat) * step @ conjugation(REFLECTION)


def state_after_steps(jitter, repeat, false_click, missed_click, count):
    """Keep both sign labels as an independent check of the reduced map."""
    positive = reported_null_map(jitter, false_click, missed_click)
    negative = reported_null_map(-jitter, false_click, missed_click)
    state_positive = vectorize(CLICK) / 2
    state_negative = state_positive.copy()
    for _ in range(count):
        state_positive, state_negative = (
            positive @ (repeat * state_positive + (1 - repeat) * state_negative),
            negative @ ((1 - repeat) * state_positive + repeat * state_negative),
        )
    return state_positive + state_negative


def capped_mean(step, cutoff, initial):
    """Sum survival probabilities by powering one augmented matrix."""
    augmented = np.zeros((10, 10), dtype=complex)
    augmented[:9, :9] = step
    augmented[9, :9] = TRACE
    augmented[9, 9] = 1
    initial_augmented = np.append(vectorize(initial), 0)
    return (np.linalg.matrix_power(augmented, cutoff) @ initial_augmented)[9].real


def remaining_probability(step, cutoff):
    """Probability of no reported click by the cutoff."""
    return (TRACE @ np.linalg.matrix_power(step, cutoff) @ vectorize(CLICK)).real


def capped_distributions(step, cutoff):
    """Return first-click masses and the remaining censored mass."""
    state = vectorize(CLICK)
    survival = 1.0
    masses = []
    for _ in range(cutoff):
        state = step @ state
        next_survival = (TRACE @ state).real
        masses.append(survival - next_survival)
        survival = next_survival
    return np.array([*masses, survival])


def check_finite_identity():
    """Compare the telescoped identity with direct branch propagation."""
    for repeat in (0.0, 0.3, 0.5, 1.0):
        for false_click, missed_click in ((0.0, 0.0), (0.07, 0.24), (0.0, 0.6)):
            step = averaged_map(0.11, repeat, false_click, missed_click)
            normalizer = 1 - false_click - missed_click
            for cutoff in (1, 2, 5, 20):
                direct = (TRACE @ state_after_steps(0.11, repeat, false_click, missed_click, cutoff)).real
                reduced = remaining_probability(step, cutoff)
                np.testing.assert_allclose(reduced, direct, atol=1e-13)
                tail = (TRACE @ np.linalg.matrix_power(step, cutoff) @ TRACE).real
                accumulated = capped_mean(step, cutoff, IDENTITY)
                predicted = (3 - tail - false_click * accumulated) / normalizer
                np.testing.assert_allclose(capped_mean(step, cutoff, CLICK), predicted, atol=1e-13)

    independent_report = averaged_map(0.11, 0.21, 0.3, 0.7)
    np.testing.assert_allclose(remaining_probability(independent_report, 12), 0.7**12)


def check_scaling():
    """Evaluate the finite cap and discrimination masses across decreasing jitter."""
    for jitter, repeat in ((0.04, 0.03), (0.02, 0.015), (0.01, 0.0075)):
        rate = 9 * repeat * jitter**2 / (1 + repeat)
        missed_click = 0.28
        false_click = rate / 2
        cutoff = round(1 / rate)
        with_defects = averaged_map(jitter, repeat, false_click, missed_click)
        alternating = averaged_map(jitter, 0, false_click, missed_click)
        leading = max(np.linalg.eigvals(with_defects), key=lambda value: value.real).real
        np.testing.assert_allclose((1 - false_click - leading) / rate, 1, atol=0.011)
        base = 2 / (1 - missed_click)
        contrast = (1 - np.exp(-1.5)) / (1.5 * (1 - missed_click))
        np.testing.assert_allclose(capped_mean(alternating, cutoff, CLICK), base, atol=0.004)
        np.testing.assert_allclose(capped_mean(with_defects, cutoff, CLICK), base + contrast, atol=0.006)

        detection_cutoff = int(np.ceil(12 * np.log(1 / rate)))
        defects_dist = capped_distributions(with_defects, detection_cutoff)
        alternating_dist = capped_distributions(alternating, detection_cutoff)
        total_variation = np.abs(defects_dist - alternating_dist).sum() / 2
        contrast_tail = defects_dist[-1] - alternating_dist[-1]
        np.testing.assert_allclose(contrast_tail / rate, 1 / (1 - missed_click), atol=0.17)
        assert 0.7 < total_variation / rate < 4
        assert alternating_dist[-1] < rate**2

        fast_false_clicks = np.sqrt(rate)
        fast_defects = averaged_map(jitter, repeat, fast_false_clicks, missed_click)
        fast_alternating = averaged_map(jitter, 0, fast_false_clicks, missed_click)
        suppressed_mean = capped_mean(fast_defects, cutoff, CLICK) - capped_mean(
            fast_alternating, cutoff, CLICK
        )
        assert 0 < suppressed_mean < 2 * np.sqrt(rate)
        print(
            f"jitter={jitter:.3f} repeat={repeat:.4f} "
            f"capped mean={capped_mean(with_defects, cutoff, CLICK):.8f} "
            f"TV/rate={total_variation / rate:.8f} "
            f"strong false-click contrast={suppressed_mean:.8f}"
        )


if __name__ == "__main__":
    check_finite_identity()
    check_scaling()
