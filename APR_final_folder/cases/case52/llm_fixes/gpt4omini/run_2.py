from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Create the Bell circuit
bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

# Create the main circuit with ancilla qubits
c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))

# Print initial ancillas
print(c.ancillas)

# Use compose instead of tensor
c.compose(bell, inplace=True)

# Print the ancillas after composition
print(c.ancillas)