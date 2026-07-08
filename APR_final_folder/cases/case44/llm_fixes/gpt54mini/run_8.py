from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, pauli_error

# Build circuit
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.h(1)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])

# Build noise model
noise_model = NoiseModel()

# Example noise on single-qubit U gates (or generic single-qubit basis gates)
single_qubit_error = depolarizing_error(0.001, 1).compose(
    pauli_error([('I', 0.99), ('Z', 0.01)])
)

# Add noise to common single-qubit gates
noise_model.add_all_qubit_quantum_error(single_qubit_error, ['u', 'u1', 'u2', 'u3', 'h'])

# Optional: two-qubit gate noise can also be added
two_qubit_error = depolarizing_error(0.001, 2)
noise_model.add_all_qubit_quantum_error(two_qubit_error, ['cx'])

# Simulate
backend = AerSimulator(noise_model=noise_model)
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()

print(result.get_counts())