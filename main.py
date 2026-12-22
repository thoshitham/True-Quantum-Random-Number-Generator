from pathlib import Path
import json

from qrng_circuit import generate_ideal_bits, generate_noisy_bits
from stats_validator import evaluate_bitstream
from post_processor import von_neumann_extractor, random_integer, generate_hex_key
from classical_baseline import generate_classical_bits
from visualizer import save_comparison_chart

OUTPUT = Path("outputs")
OUTPUT.mkdir(exist_ok=True)

def save_report(name, bits, report):
    (OUTPUT / f"{name}_bits.txt").write_text(bits, encoding="utf-8")
    (OUTPUT / f"{name}_report.json").write_text(
        json.dumps(report, indent=4), encoding="utf-8"
    )

def show_report(title, report):
    print(f"\n--- {title} ---")
    for key, value in report.items():
        print(f"{key}: {value}")

def main():
    shots = 4096
    print("=" * 62)
    print("TRUE QUANTUM RANDOM NUMBER GENERATOR (QRNG) & STATISTICAL TESTER")
    print("=" * 62)
    print(f"Generating {shots} samples for each source...\n")

    # Local ideal simulator: useful for testing, but not physical quantum entropy.
    ideal_bits = generate_ideal_bits(shots=shots, num_qubits=8)
    classical_bits = generate_classical_bits(len(ideal_bits))
    noisy_bits = generate_noisy_bits(shots=shots, num_qubits=8)

    ideal_report = evaluate_bitstream(ideal_bits)
    classical_report = evaluate_bitstream(classical_bits)
    noisy_report = evaluate_bitstream(noisy_bits)

    save_report("ideal_simulator", ideal_bits, ideal_report)
    save_report("classical_prng", classical_bits, classical_report)
    save_report("noisy_simulator_raw", noisy_bits, noisy_report)

    show_report("IDEAL QISKIT SIMULATOR", ideal_report)
    show_report("CLASSICAL PYTHON PRNG", classical_report)
    show_report("NOISY QISKIT SIMULATOR - RAW", noisy_report)

    extracted_bits = von_neumann_extractor(noisy_bits)
    if extracted_bits:
        extracted_report = evaluate_bitstream(extracted_bits)
        save_report("noisy_simulator_extracted", extracted_bits, extracted_report)
        show_report("NOISY SIMULATOR - VON NEUMANN OUTPUT", extracted_report)
    else:
        print("\nVon Neumann extractor produced no bits in this run.")

    # Demonstration utilities use the ideal simulator bitstream.
    print("\n--- QRNG UTILITY DEMONSTRATION ---")
    print("Random integer between 1 and 6:", random_integer(ideal_bits, 1, 6))
    print("Example 128-bit hex token:", generate_hex_key(ideal_bits, 128))

    save_comparison_chart({
        "Ideal simulator": ideal_report,
        "Classical PRNG": classical_report,
        "Noisy raw": noisy_report,
    }, OUTPUT / "entropy_comparison.png")

    print("\nFiles saved in the 'outputs' folder.")
    print("IMPORTANT: Local simulator output is not physical quantum randomness.")
    print("A real QPU run is required to claim entropy sourced from quantum hardware.")

if __name__ == "__main__":
    main()
