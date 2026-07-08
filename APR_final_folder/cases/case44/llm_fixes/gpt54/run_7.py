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

# Build a modern Aer noise model roughly analogous to the old intent
noise_model = NoiseModel()

# Old code had entries under 'U'; in modern Qiskit, H is typically decomposed to basis gates.
# We attach errors to a representative 1-qubit gate set.
p_depol = 0.001
p_pauli_z = 0.01

# Depolarizing error for 1-qubit gates
err_depol = depolarizing_error(p_depol, 1)

# Pauli error: old p_pauli=[0, 0, 0.01] corresponds to X=0, Y=0, Z=0.01
err_pauli = pauli_error([('Z', p_pauli_z), ('I', 1 - p_pauli_z)])

# Coherent unitary error from the provided matrix
u_error_matrix = np.array([
    [1, 0],
    [0.995004165, 0.099833417]
], dtype=complex)

# The old matrix is not unitary as written, so we should not pass it directly as a unitary error.
# Replace it with a valid small coherent rotation approximating the likely intent.
theta = 0.1
valid_unitary = np.array([
    [np.cos(theta / 2), -np.sin(theta / 2)],
    [np.sin(theta / 2),  np.cos(theta / 2)]
], dtype=complex)
err_coherent = coherent_unitary_error(Operator(valid_unitary))

# Compose the 1-qubit errors
combined_1q_error = err_coherent.compose(err_pauli).compose(err_depol)

# Apply to common 1-qubit basis gates used during transpilation
for gate in ['u', 'u1', 'u2', 'u3', 'sx', 'x', 'rz']:
    try:
        noise_model.add_all_qubit_quantum_error(combined_1q_error, gate)
    except Exception:
        pass

# Simulator
sim = AerSimulator(noise_model=noise_model)

# Transpile and run
tqc = transpile(qc, sim)
result = sim.run(tqc, shots=1024).result()

print(result.get_counts())