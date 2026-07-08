from qiskit import QuantumCircuit

# Create a quantum circuit with 1 qubit
qc = QuantumCircuit(1)

# Use the u gate for a phase shift. Here, we can use (0, 0.24, 0) which is equivalent to u1(0.24)
qc.u(0, 0.24, 0, 0)

# Print the decomposed circuit
print(qc.decompose())