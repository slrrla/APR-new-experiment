from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, pauli_error

# Build the circuit
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.h(1)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])

# Build a noise model similar in spirit to the original parameters
noise_model = NoiseModel()

# Example: add a 1-qubit noise channel for single-qubit gates
depol = depolarizing_error(0.001, 1)
pauli = pauli_error([("X", 0.0), ("Y", 0.0), ("Z", 0.01), ("I", 0.99)])

# Compose the errors to approximate the original intent
combined_1q_error = depol.compose(pauli)

# Apply to common single-qubit basis gates
noise_model.add_all_qubit_quantum_error(combined_1q_error, ["u", "u1", "u2", "u3", "h", "x", "y", "z"])

# Use Aer simulator with noise
backend = AerSimulator(noise_model=noise_model)

# Transpile for the simulator
tqc = transpile(qc, backend)

# Run
result = backend.run(tqc, shots=1024).result()
print(result.get_counts())