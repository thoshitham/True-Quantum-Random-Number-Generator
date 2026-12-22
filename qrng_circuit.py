"""Quantum circuit generation using Qiskit and Qiskit Aer."""
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, ReadoutError, thermal_relaxation_error

def build_qrng_circuit(num_qubits=8):
    """Create a parallel Hadamard circuit and measure every qubit."""
    circuit = QuantumCircuit(num_qubits, num_qubits)
    circuit.h(range(num_qubits))
    circuit.measure(range(num_qubits), range(num_qubits))
    return circuit

def _run_and_collect(simulator, circuit, shots):
    compiled = transpile(circuit, simulator)
    result = simulator.run(compiled, shots=shots, memory=True).result()
    # get_memory preserves the chronological order of individual shots.
    memory = result.get_memory(compiled)
    return "".join(bitstring.replace(" ", "") for bitstring in memory)

def generate_ideal_bits(shots=4096, num_qubits=8):
    """Generate bits with an ideal local Aer simulator."""
    simulator = AerSimulator()
    circuit = build_qrng_circuit(num_qubits)
    return _run_and_collect(simulator, circuit, shots)

def build_noise_model():
    """Model T1/T2 relaxation plus asymmetric measurement readout errors."""
    noise_model = NoiseModel()

    # Illustrative hardware parameters (nanoseconds); not a calibration of a real device.
    t1_ns = 50_000
    t2_ns = 70_000
    gate_time_ns = 50
    thermal_error = thermal_relaxation_error(t1_ns, t2_ns, gate_time_ns)
    noise_model.add_all_qubit_quantum_error(thermal_error, ["id"])

    # Rows: prepared 0/1; columns: reported 0/1.
    # 0 -> 1 error = 2%; 1 -> 0 error = 12% (asymmetric readout).
    readout_error = ReadoutError([[0.98, 0.02], [0.12, 0.88]])
    noise_model.add_all_qubit_readout_error(readout_error)
    return noise_model

def generate_noisy_bits(shots=4096, num_qubits=8):
    """Generate bits with an illustrative noisy Aer simulator."""
    circuit = QuantumCircuit(num_qubits, num_qubits)
    circuit.h(range(num_qubits))
    # An idle gate gives the T1/T2 noise model a gate on which to act.
    circuit.id(range(num_qubits))
    circuit.measure(range(num_qubits), range(num_qubits))

    simulator = AerSimulator(noise_model=build_noise_model())
    return _run_and_collect(simulator, circuit, shots)
