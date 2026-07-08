from qiskit import QuantumCircuit

# Create a quantum circuit with 1 qubit
qc = QuantumCircuit(1)

# Replace u1 with u, using u(0, 0.24, 0) to achieve the equivalent effect of u1(0.24, 0)
qc.u(0, 0.24, 0, 0)

# Print the decomposed circuit
print(qc.decompose())