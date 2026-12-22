
"""Generate QRNG statistical comparison charts."""

import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def save_comparison_chart(reports, output_path):

    names = list(reports.keys())
    output_dir = os.path.dirname(output_path)

    # GRAPH 1: Shannon Entropy Comparison
    entropies = [
        reports[name]["shannon_entropy_bits_per_bit"]
        for name in names
    ]

    plt.figure(figsize=(9, 5))
    plt.bar(names, entropies)
    plt.ylim(0, 1.05)
    plt.ylabel("Shannon Entropy (bits per bit)")
    plt.title("QRNG and Classical PRNG Entropy Comparison")
    plt.xticks(rotation=15, ha="right")
    plt.tight_layout()
    plt.savefig(output_path, dpi=160)
    plt.close()

    # GRAPH 2: Zero vs One Distribution
    zeros = [reports[name]["zero_percentage"] for name in names]
    ones = [reports[name]["one_percentage"] for name in names]

    x = range(len(names))
    width = 0.35

    plt.figure(figsize=(10, 5))
    plt.bar([i - width/2 for i in x], zeros, width, label="Zeros")
    plt.bar([i + width/2 for i in x], ones, width, label="Ones")
    plt.axhline(50, linestyle="--", label="Expected 50%")
    plt.ylabel("Percentage (%)")
    plt.title("Zero vs One Distribution")
    plt.xticks(list(x), names, rotation=15, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "bit_distribution.png"), dpi=160)
    plt.close()

    # GRAPH 3: Chi-square p-value Comparison
    chi_values = [
        max(reports[name]["chi_square_p_value"], 1e-300)
        for name in names
    ]

    plt.figure(figsize=(9, 5))
    plt.bar(names, chi_values)
    plt.axhline(0.05, linestyle="--", label="Significance level (0.05)")
    plt.yscale("log")
    plt.ylabel("Chi-square p-value (log scale)")
    plt.title("Chi-square Uniformity Test Comparison")
    plt.xticks(rotation=15, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "chi_square_comparison.png"), dpi=160)
    plt.close()

    # GRAPH 4: Runs Test p-value Comparison
    runs_values = [
        max(reports[name]["runs_p_value"], 1e-300)
        for name in names
    ]

    plt.figure(figsize=(9, 5))
    plt.bar(names, runs_values)
    plt.axhline(0.05, linestyle="--", label="Significance level (0.05)")
    plt.yscale("log")
    plt.ylabel("Runs test p-value (log scale)")
    plt.title("Runs Test Independence Comparison")
    plt.xticks(rotation=15, ha="right")
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, "runs_test_comparison.png"), dpi=160)
    plt.close()

    print("\nFour comparison graphs saved successfully!")
