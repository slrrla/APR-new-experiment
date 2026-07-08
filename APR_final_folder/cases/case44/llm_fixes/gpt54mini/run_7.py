from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, pauli_error

# Build the circuit
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.h(1)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])

# Build a noise model
noise_model = NoiseModel()

# Example single-qubit noise on u gates (modern equivalent of legacy "U" noise)
# If you want a generic 1-qubit gate noise model, attach it to common 1-qubit basis gates.
depol = depolarizing_error(0.001, 1)
pauli = pauli_error([('X', 0.0), ('Y', 0.0), ('Z', 0.01), ('I', 0.99)])

# Compose errors for 1-qubit gates
one_qubit_error = depol.compose(pauli)

# Add to common 1-qubit basis gates
for gate in ['u', 'u1', 'u2', 'u3', 'h']:
    noise_model.add_all_qubit_quantum_error(one_qubit_error, gate)

# Run simulation
simulator = AerSimulator(noise_model=noise_model)
result = simulator.run(qc, shots=1024).result()

print(result.get_counts())