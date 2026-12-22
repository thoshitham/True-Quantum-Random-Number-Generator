# Project 11: Quantum Random Number Generator (QRNG) & Statistical Tester

## Project overview
This project builds a Python application that generates binary samples with Qiskit Aer, compares them with a classical Python pseudorandom baseline, evaluates statistical properties, models selected noise effects, and demonstrates Von Neumann post-processing.

**Scientific limitation:** Aer is a classical simulator. Its sampling is not a physical quantum entropy source. Do not describe local simulator output as true hardware quantum randomness. A real quantum processing unit (QPU) run is required to claim entropy sourced from physical quantum measurements.

## Requirements
- Python 3.10 or later (standard/GIL-enabled build recommended)
- VS Code with the Python extension
- Internet connection for first-time package installation

## Setup in VS Code (Windows PowerShell)
Open this folder in VS Code, then open Terminal → New Terminal.

Create and activate a virtual environment:
```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt terminal and run:
```cmd
.venv\Scripts\activate.bat
```

Install dependencies:
```powershell
python -m pip install --upgrade pip setuptools wheel
python -m pip install -r requirements.txt
```

Check installation:
```powershell
python -c "import qiskit, qiskit_aer, numpy, scipy, matplotlib; print('All libraries installed')"
```

## Run
```powershell
python main.py
```

Generated reports and bitstreams are saved in `outputs/`. The entropy chart is saved as `outputs/entropy_comparison.png`.

## Project files
- `main.py` — runs the complete experiment and saves reports.
- `qrng_circuit.py` — creates Hadamard circuits and runs ideal/noisy Aer simulations.
- `classical_baseline.py` — generates a classical pseudorandom comparison stream.
- `stats_validator.py` — calculates Shannon entropy, Pearson chi-square and Wald-Wolfowitz runs statistics.
- `post_processor.py` — implements the Von Neumann extractor, bounded integer helper and hex token helper.
- `visualizer.py` — saves the entropy comparison chart.
- `requirements.txt` — Python dependencies.

## How the experiment works
1. An 8-qubit register receives a Hadamard gate on each qubit.
2. Each qubit is measured into a classical bit.
3. Repeated circuit shots produce a chronological stream of measured bits.
4. The same number of bits is generated using Python's `random` module for a baseline.
5. Both streams are evaluated using empirical Shannon entropy, a Pearson chi-square balance test, and a Wald-Wolfowitz runs test.
6. A noisy Aer run adds illustrative T1/T2 relaxation and asymmetric readout error.
7. The Von Neumann extractor processes non-overlapping pairs: `01` becomes `0`, `10` becomes `1`, and `00`/`11` are discarded.

## Interpreting statistical tests
- Shannon entropy near 1 bit/bit indicates a near-balanced binary stream; it does not prove cryptographic security or independence.
- For the chi-square and runs tests, a p-value above 0.05 means the test did not detect a statistically significant departure at the 5% level. It does not prove the generator is random.
- Preserve the chronological shot sequence for the runs test. Do not reconstruct it from aggregated counts.
- The Von Neumann extractor removes a fixed single-bit bias under the assumption that input bits are independent and identically distributed. It does not repair arbitrary correlations or all hardware noise.

## Important implementation notes
- The noise parameters in `qrng_circuit.py` are illustrative, not measured hardware calibration data.
- The classical `random` module is used only as an educational baseline, not for security-sensitive key generation.
- The hex-key helper converts the supplied bitstream; it does not certify that the bits are cryptographically secure. Do not use simulator output for real secrets.
- The bounded integer helper uses rejection sampling on the provided stream. If the stream is exhausted, it falls back to `secrets.randbelow` to avoid returning a biased value; the fallback is not quantum-derived.

## Suggested submission evidence
Capture your own terminal output, generated chart, and JSON reports after running the program. Report the actual measured values from your run; do not copy hypothetical values. Explain that local Aer simulation is not physical quantum entropy. If you later obtain QPU access, add a separate hardware experiment and document the device, date, shots, and measurement method.

## Academic integrity
Review and understand each module before presenting it. Acknowledge external references and AI assistance according to your internship or institution's rules.
