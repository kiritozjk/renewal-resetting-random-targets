"""Numerical checks for resetting-first-passage.md using the standard library.

Run with Python 3. The integrations use conditional single-attempt quantities,
independently of the Green-kernel lower bound and closed-form target averages.
"""

import math


def simpson_nodes(lower, upper, panels):
    if panels <= 0 or panels % 2:
        raise ValueError("Simpson integration requires an even panel count")
    step = (upper - lower) / panels
    for index in range(panels + 1):
        weight = 1 if index in (0, panels) else (4 if index % 2 else 2)
        yield lower + index * step, step * weight / 3


def integral(function, lower, upper, panels):
    return math.fsum(weight * function(x) for x, weight in simpson_nodes(lower, upper, panels))


def lomax_mean(k, dimension):
    # Units are D = ell = a = 1. Integrate over log(A), A ~ Gamma(k, 1).
    # Two sets of weights include the density, and for time, 1/rate = 1/A^2.
    rate_nodes = []
    for v, weight in simpson_nodes(-80, 5, 850):
        a_rate = math.exp(v)
        probability_weight = weight * math.exp(k * v - a_rate) / math.gamma(k)
        time_weight = weight * math.exp((k - 2) * v - a_rate) / math.gamma(k)
        rate_nodes.append((a_rate, probability_weight, time_weight))

    def target_integrand(z):
        distance = math.expm1(z)
        # For a sphere the eventual free hitting probability is a/(a+y).
        geometry = 1.0 if dimension == 1 else math.exp(-z)
        success = geometry * math.fsum(
            weight * math.exp(-a_rate * distance) for a_rate, weight, _ in rate_nodes
        )
        duration = math.fsum(
            weight * ((1 - geometry) - geometry * math.expm1(-a_rate * distance))
            for a_rate, _, weight in rate_nodes
        )
        # z=log(1+y) turns the target measure into an exponential density.
        return (2 * k - 1) * math.exp(-(2 * k - 1) * z) * duration / success

    return integral(target_integrand, 0, 40, 4000)


def changed_first_rate_mean(r):
    # z=sqrt(r/D)*x. The first cycle uses 4r; all later cycles use r.
    def integrand(z):
        first_failure = -math.expm1(-2 * z)
        first_duration = first_failure / (4 * r)
        later_duration = math.expm1(z) / r
        return 2 * math.exp(-2 * z) * (first_duration + first_failure * later_duration)

    return integral(integrand, 0, 45, 9000)


def green_kernel_pair(dimension, distance, duration, diffusivity):
    # Deterministic horizon. The left side integrates the free survival in time.
    # The right side integrates the success probability times K in space.
    radius = 0 if dimension == 1 else 1

    def hit(gap, time):
        if time == 0:
            return 0.0
        geometry = 1.0 if dimension == 1 else radius / (radius + gap)
        return geometry * math.erfc(gap / math.sqrt(4 * diffusivity * time))

    left = integral(lambda time: 1 - hit(distance, time), 0, duration, 1200)

    def spatial_integrand(gap):
        nearer = min(distance, gap)
        if dimension == 1:
            kernel = nearer / diffusivity
        else:
            kernel = nearer / (diffusivity * radius * (radius + nearer))
        return kernel * hit(gap, duration) * (radius + gap) ** (dimension - 1)

    upper = distance + 20 * math.sqrt(diffusivity * duration)
    right = integral(spatial_integrand, 0, distance, 800)
    right += integral(spatial_integrand, distance, upper, 2400)
    return left, right


def check(label, actual, expected, tolerance=3e-8):
    error = abs(actual - expected)
    print(f"{label:29s}  computed={actual:.12g}  reference={expected:.12g}  abs_error={error:.3g}")
    if error > tolerance or not math.isfinite(error):
        raise ArithmeticError(f"{label} exceeds absolute tolerance {tolerance:g}")


if __name__ == "__main__":
    check("Lomax k=2, one dimension", lomax_mean(2, 1), 3)
    check("Lomax k=3, one dimension", lomax_mean(3, 1), 5 / 12)
    check("Lomax k=3, three dimensions", lomax_mean(3, 3), 5 / 3)
    for r in (1, 0.7):
        check(f"First 4r, then r={r:g}", changed_first_rate_mean(r), 23 / (24 * r))
    for d in (1, 3):
        for gap in (0.4, 1.7):
            left, right = green_kernel_pair(d, gap, duration=0.8, diffusivity=1.4)
            check(f"Green kernel d={d}, gap={gap}", right, left)
