import numpy as np
from scipy.stats import norm

ALPHA = 0.05   # significance level, two-sided
POWER = 0.80   # chance of detecting a real effect

# Assumptions (replace with real numbers when you have them)
BASELINE_RATE = 0.20   # share of messages answered within 1 hour, control
TEST_RATE = 0.22       # the lift we want to detect (+2 points)
OPTOUT_RATE = 0.05     # guardrail: share who turn notifications off


def sample_size_per_group(p1, p2, alpha=ALPHA, power=POWER):
    """Users needed per group for a two-proportion test."""
    z_alpha = norm.ppf(1 - alpha / 2)
    z_beta = norm.ppf(power)
    p_bar = (p1 + p2) / 2
    numerator = (
        z_alpha * np.sqrt(2 * p_bar * (1 - p_bar))
        + z_beta * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))
    ) ** 2
    return int(np.ceil(numerator / (p2 - p1) ** 2))


def two_proportion_test(x1, n1, x2, n2, alpha=ALPHA):
    """Compare two proportions. Returns the difference, its CI, and the p-value."""
    p1, p2 = x1 / n1, x2 / n2
    diff = p2 - p1

    # Pooled standard error for the z-test
    p_pool = (x1 + x2) / (n1 + n2)
    se_pool = np.sqrt(p_pool * (1 - p_pool) * (1 / n1 + 1 / n2))
    z = diff / se_pool
    p_value = 2 * (1 - norm.cdf(abs(z)))

    # Unpooled standard error for the confidence interval
    se = np.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    z_crit = norm.ppf(1 - alpha / 2)
    return diff, diff - z_crit * se, diff + z_crit * se, p_value


# 1) Sample size
n = sample_size_per_group(BASELINE_RATE, TEST_RATE)
print(f"Users needed per group: {n}")

# 2) Simulate the experiment (replace with real data when you have it)
rng = np.random.default_rng(42)  # fixed seed so results repeat
control_responded = rng.binomial(1, BASELINE_RATE, n)
test_responded = rng.binomial(1, TEST_RATE, n)
control_optout = rng.binomial(1, OPTOUT_RATE, n)
test_optout = rng.binomial(1, OPTOUT_RATE, n)

# 3) Primary metric: responded within 1 hour
x1, x2 = control_responded.sum(), test_responded.sum()
diff, lo, hi, p = two_proportion_test(x1, n, x2, n)
print("\nPRIMARY: responded within 1 hour")
print(f"  Control: {x1 / n:.1%}   Test: {x2 / n:.1%}")
print(f"  Difference: {diff * 100:+.2f} points, 95% CI [{lo * 100:+.2f}, {hi * 100:+.2f}]")
print(f"  p-value: {p:.4f}")

# 4) Guardrail: notification opt-outs
y1, y2 = control_optout.sum(), test_optout.sum()
g_diff, g_lo, g_hi, g_p = two_proportion_test(y1, n, y2, n)
print("\nGUARDRAIL: turned notifications off")
print(f"  Control: {y1 / n:.1%}   Test: {y2 / n:.1%}")
print(f"  Difference: {g_diff * 100:+.2f} points, 95% CI [{g_lo * 100:+.2f}, {g_hi * 100:+.2f}]")
print(f"  p-value: {g_p:.4f}")

# 5) Decision rule
ship = (p < ALPHA) and (diff > 0) and (g_diff <= 0 or g_p >= ALPHA)
print("\nDecision:", "SHIP" if ship else "DO NOT SHIP (yet)")