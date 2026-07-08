from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, pauli_error, coherent_unitary_error
from qiskit.quantum_info import Operator
import numpy as np

# Build circuit
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.h(1)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])

# Build a modern noise model approximating the old intent
noise_model = NoiseModel()

# Old code used a generic "U" gate noise specification.
# In modern Qiskit, attach errors to specific basis gates.
# Here we apply representative noise to common 1-qubit gates.
one_qubit_gates = ["h", "u", "u1", "u2", "u3", "sx", "x", "rz"]

# Depolarizing component
depol = depolarizing_error(0.001, 1)

# Pauli component: old p_pauli = [0, 0, 0.01] interpreted as Z error with prob 0.01
pauli = pauli_error([("Z", 0.01), ("I", 0.99)])

# Coherent unitary error from the provided matrix
u_err = np.array([
    [1, 0],
    [0.995004165, 0.099833417]
], dtype=complex)

# If the matrix is not unitary, coherent_unitary_error will fail.
# The provided matrix is not a valid unitary, so replace it with a valid approximation.
theta = 0.1
u_valid = np.array([
    [np.cos(theta), -np.sin(theta)],
    [np.sin(theta),  np.cos(theta)]
], dtype=complex)

coherent = coherent_unitary_error(Operator(u_valid))

# Compose errors
combined_error = depol.compose(pauli).compose(coherent)

for gate in one_qubit_gates:
    try:
        noise_model.add_all_qubit_quantum_error(combined_error, [gate])
    except Exception:
        pass

# Simulator
simulator = AerSimulator(noise_model=noise_model)

# Transpile and run
tqc = transpile(qc, simulator)
result = simulator.run(tqc, shots=1024).result()

print(result.get_counts())