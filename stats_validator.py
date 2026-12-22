"""Statistical tests for binary bitstreams."""
import math
from scipy.stats import chisquare, norm

def shannon_entropy(bits):
    """Empirical Shannon entropy per bit, in bits (maximum = 1)."""
    if not bits:
        return 0.0
    zeros = bits.count("0")
    ones = bits.count("1")
    entropy = 0.0
    for count in (zeros, ones):
        if count:
            probability = count / len(bits)
            entropy -= probability * math.log2(probability)
    return entropy

def chi_square_uniformity(bits):
    """Pearson chi-square goodness-of-fit test for equal 0/1 frequency."""
    if not bits:
        return {"chi_square": None, "p_value": None}
    zeros = bits.count("0")
    ones = bits.count("1")
    if zeros + ones == 0:
        return {"chi_square": None, "p_value": None}
    statistic, p_value = chisquare([zeros, ones], f_exp=[len(bits) / 2, len(bits) / 2])
    return {"chi_square": float(statistic), "p_value": float(p_value)}

def runs_test(bits):
    """Wald-Wolfowitz runs test using its normal approximation."""
    n0 = bits.count("0")
    n1 = bits.count("1")
    n = n0 + n1
    if n0 == 0 or n1 == 0 or n < 2:
        return {"runs": None, "z_score": None, "p_value": None}

    runs = 1 + sum(bits[i] != bits[i - 1] for i in range(1, n))
    expected = 1 + (2 * n0 * n1) / n
    variance = (
        2 * n0 * n1 * (2 * n0 * n1 - n)
        / (n * n * (n - 1))
    )
    if variance <= 0:
        return {"runs": int(runs), "z_score": None, "p_value": None}
    # Continuity correction for the discrete runs statistic.
    z = (abs(runs - expected) - 0.5) / math.sqrt(variance)
    p_value = 2 * norm.sf(max(0.0, z))
    return {"runs": int(runs), "z_score": float(z), "p_value": float(p_value)}

def evaluate_bitstream(bits):
    bits = "".join(ch for ch in bits if ch in "01")
    if not bits:
        raise ValueError("The bitstream is empty.")
    zeros = bits.count("0")
    ones = bits.count("1")
    chi = chi_square_uniformity(bits)
    runs = runs_test(bits)
    return {
        "total_bits": len(bits),
        "zeros": zeros,
        "ones": ones,
        "zero_percentage": round(100 * zeros / len(bits), 3),
        "one_percentage": round(100 * ones / len(bits), 3),
        "shannon_entropy_bits_per_bit": round(shannon_entropy(bits), 6),
        "chi_square_statistic": chi["chi_square"],
        "chi_square_p_value": chi["p_value"],
        "runs_count": runs["runs"],
        "runs_z_score": runs["z_score"],
        "runs_p_value": runs["p_value"],
        "chi_square_interpretation_at_0.05": (
            "No significant imbalance detected" if chi["p_value"] is not None and chi["p_value"] > 0.05
            else "Potential imbalance detected"
        ),
        "runs_interpretation_at_0.05": (
            "No significant departure from independence detected"
            if runs["p_value"] is not None and runs["p_value"] > 0.05
            else "Potential dependence detected"
        ),
    }
