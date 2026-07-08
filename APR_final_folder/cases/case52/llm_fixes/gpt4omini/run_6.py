from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Create the Bell state circuit
bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

# Create the main circuit with ancilla qubits
c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))
print(c.ancillas)

# Compose the Bell circuit into the main circuit without duplicating ancillas
c.compose(bell, inplace=True)
print(c.ancillas)