"""Independent checks for stationary monitored recurrence."""
import numpy as np

RNG = np.random.default_rng(57121)


def dagger(matrix):
    return matrix.conjugate().T


def check_stationary_identity():
    dimension, rank, horizon = 5, 2, 13
    projector = np.diag([1] * rank + [0] * (dimension - rank))
    failure = np.eye(dimension) - projector
    operators = []
    for _ in range(7):
        raw = RNG.normal(size=(dimension, dimension)) + 1j * RNG.normal(
            size=(dimension, dimension)
        )
        unitary, _ = np.linalg.qr(raw)
        operators.append(failure @ unitary)

    return_means = []
    survival_traces = []
    for phase in range(len(operators)):
        product = np.eye(dimension)
        capped_mean = 0.0
        for attempt in range(horizon):
            capped_mean += np.linalg.norm(product @ projector, "fro") ** 2 / rank
            product = operators[(phase + attempt) % len(operators)] @ product
        return_means.append(capped_mean)
        survival_traces.append(np.linalg.norm(product, "fro") ** 2)
    residual = abs(np.mean(return_means) - (dimension - np.mean(survival_traces)) / rank)
    assert residual < 1e-12
    print(f"Stationary trace identity residual = {residual:.2g}")


def check_spectral_notches():
    energies = np.array([-1, 1, 0.2, -0.45, 0.9])
    unitary = np.diag(-np.exp(-1j * np.pi * energies))
    hamiltonian = np.diag(energies)
    detector = RNG.normal(size=5) + 1j * RNG.normal(size=5)
    detector /= np.linalg.norm(detector)
    dark = np.zeros_like(detector)
    dark[:2] = np.array([-detector[1].conjugate(), detector[0].conjugate()])
    dark /= np.linalg.norm(dark)
    detector_and_dark = np.column_stack([detector, dark])
    bright = np.linalg.qr(detector_and_dark, mode="complete")[0][:, 2:]
    compressed = dagger(bright) @ unitary @ bright
    readout = detector.conjugate() @ unitary @ bright
    direction = hamiltonian @ dark
    slope = np.vdot(detector, direction)
    source = dagger(bright) @ direction
    phases = np.diag(unitary)[2:]
    identity = np.eye(bright.shape[1])

    def actual(z):
        return slope + z * readout @ np.linalg.solve(identity - z * compressed, source)

    def predicted(z):
        return slope * np.prod(1 - z * phases) / np.linalg.det(identity - z * compressed)

    grid = np.exp(2j * np.pi * np.arange(256) / 256)
    residual = max(abs(actual(z) - predicted(z)) for z in grid)
    notch_residual = max(abs(actual(1 / phase)) for phase in phases)
    assert residual < 1e-12 and notch_residual < 1e-12
    print(f"Spectral filter residual = {residual:.2g}, notch residual = {notch_residual:.2g}")


def triangle_channel(epsilon, repeat_probability):
    energy = np.sqrt(3) * np.array([-1, 0, 1])
    dark = np.array([1, 0, -1]) / np.sqrt(2)
    bright = np.array([1, -2, 1]) / np.sqrt(6)
    basis = np.column_stack([dark, bright])
    flip = np.diag([-1, 1])
    unitary = np.diag(np.exp(-1j * energy * (np.pi / np.sqrt(3) + epsilon)))
    step = dagger(basis) @ unitary @ basis
    swapped_step = step @ flip
    matrix = repeat_probability * np.kron(step.conjugate(), step)
    matrix += (1 - repeat_probability) * np.kron(swapped_step.conjugate(), swapped_step)
    return matrix


def triangle_statistics(epsilon, repeat_probability, horizon):
    channel = triangle_channel(epsilon, repeat_probability)
    leading_eigenvalue = np.max(np.linalg.eigvals(channel).real)
    identity = np.eye(2).flatten()
    survival_trace = np.vdot(identity, np.linalg.matrix_power(channel, horizon - 1) @ identity)
    return leading_eigenvalue, (3 - survival_trace).real


def check_triangle():
    for repeat_probability in (0.01, 0.2, 0.5, 0.9):
        epsilon = 0.001
        rate = 9 * repeat_probability / (1 + repeat_probability)
        eigenvalue, _ = triangle_statistics(epsilon, repeat_probability, 100)
        assert abs((1 - eigenvalue) / epsilon**2 - rate) < 2e-5

    for epsilon in (0.02, 0.13, 0.5):
        for horizon in (1, 2, 7, 15):
            _, mean = triangle_statistics(epsilon, 0, horizon)
            bright = (2 * np.cos(np.sqrt(3) * epsilon) - 1) / 3
            assert abs(mean - (2 - bright ** (2 * (horizon - 1)))) < 1e-12

    for epsilon, repeat_probability in ((0.02, 0.02), (0.01, 0.01), (0.005, 0.005)):
        product = repeat_probability * epsilon**2
        horizon = round(0.1 / product)
        eigenvalue, mean = triangle_statistics(epsilon, repeat_probability, horizon)
        print(
            f"Rare defects: epsilon={epsilon:g}, p={repeat_probability:g}, "
            f"(1-lambda)/(p epsilon²)={(1-eigenvalue)/product:.6f}, "
            f"N={horizon}, capped mean={mean:.6f}"
        )
    assert abs(mean - (3 - np.exp(-0.9))) < 0.003
    print(f"Rare-defect limit: rate coefficient 9, capped mean {3-np.exp(-0.9):.6f}")


def check_quartic_protection():
    import sympy as sp

    z = sp.symbols("z")
    energies = (0, 4, 1, 3)
    cumulative_offsets = (1, 1, 0, 0)
    rows = [
        [(sp.I ** (-j * energy)) * z ** (energy * offset) for energy in energies]
        for j, offset in enumerate(cumulative_offsets, 1)
    ]
    determinant = 2 * z * (z - 1) ** 2 * (z + 1) ** 2 * (z**2 + 1)
    assert sp.expand(sp.Matrix(rows).det() - determinant) == 0

    detector = np.ones(4) / 2
    no_click = np.eye(4) - np.outer(detector, detector)
    for epsilon in (0.05, 0.025, 0.0125, 0.00625):
        floquet = np.eye(4)
        for offset in (1, 0, -1, 0):
            unitary = np.diag(np.exp(-1j * np.asarray(energies) * (np.pi / 2 + epsilon * offset)))
            floquet = no_click @ unitary @ floquet
        leading = max(abs(np.linalg.eigvals(floquet)))
        rate = (1 - leading**2) / epsilon**4
        print(f"Quartic notch: epsilon={epsilon:g}, per-cycle coefficient={rate:.6f}")
    assert abs(rate - 2) < 0.0003


if __name__ == "__main__":
    check_stationary_identity()
    check_spectral_notches()
    check_triangle()
    check_quartic_protection()
