from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, pauli_error

# Build circuit
qc = QuantumCircuit(2, 2)
qc.h(0)
qc.h(1)
qc.cx(0, 1)
qc.measure([0, 1], [0, 1])

# Build a noise model
noise_model = NoiseModel()

# Example single-qubit noise on U-gates is not directly expressed with legacy "U_error"
# in modern Qiskit. Use explicit quantum errors attached to gate names as needed.
# Here we add a simple depolarizing + Pauli error model for common 1-qubit gates.
single_qubit_error = depolarizing_error(0.001, 1).compose(
    pauli_error([("I", 0.99), ("Z", 0.01)])
)

# Add noise to standard 1-qubit gates
for gate in ["u", "u1", "u2", "u3", "h", "x", "y", "z"]:
    noise_model.add_all_qubit_quantum_error(single_qubit_error, gate)

# Optional: add a 2-qubit error for cx
cx_error = depolarizing_error(0.001, 2)
noise_model.add_all_qubit_quantum_error(cx_error, "cx")

# Simulator
simulator = AerSimulator(noise_model=noise_model)

# Transpile for simulator
tqc = transpile(qc, simulator)

# Run
result = simulator.run(tqc, shots=1024).result()
print(result.get_counts())