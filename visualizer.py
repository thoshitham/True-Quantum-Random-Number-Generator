"""Create a simple entropy comparison chart."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def save_comparison_chart(reports, output_path):
    names = list(reports.keys())
    entropies = [
        reports[name]["shannon_entropy_bits_per_bit"] for name in names
    ]
    plt.figure(figsize=(8, 5))
    plt.bar(names, entropies)
    plt.ylim(0, 1.05)
    plt.ylabel("Shannon entropy (bits per bit)")
    plt.title("QRNG and Classical PRNG Entropy Comparison")
    plt.xticks(rotation=15, ha="right")
    plt.tight_layout()
    plt.savefig(output_path, dpi=160)
    plt.close()
