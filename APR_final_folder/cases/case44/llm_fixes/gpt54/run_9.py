from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator
from qiskit_aer.noise import NoiseModel, depolarizing_error, pauli_error

# Build circuit
q = QuantumRegister(2, name="q")
c = ClassicalRegister(2, name="c")
qc = QuantumCircuit(q, c)

qc.h(q[0])
qc.h(q[1])
qc.cx(q[0], q[1])
qc.measure(q, c)

# Build a modern noise model
noise_model = NoiseModel()

# Approximate the old single-qubit "U" noise intent using supported Aer errors.
# Apply to basis 1-qubit gates that the transpiler may use.
single_qubit_depol = depolarizing_error(0.001, 1)

# Old p_pauli = [0, 0, 0.01] corresponds to X, Y, Z probabilities.
# Convert to a Pauli channel: 99% identity, 1% Z error.
single_qubit_pauli = pauli_error([
    ("I", 0.99),
    ("Z", 0.01),
])

combined_1q_error = single_qubit_depol.compose(single_qubit_pauli)

for gate in ["h", "sx", "x", "rz", "u", "u1", "u2", "u3"]:
    try:
        noise_model.add_all_qubit_quantum_error(combined_1q_error, gate)
    except Exception:
        pass

# Simulator
simulator = AerSimulator(noise_model=noise_model)

# Transpile for the simulator basis gates
tqc = transpile(qc, simulator)

# Run
result = simulator.run(tqc, shots=1024).result()
print(result.get_counts())