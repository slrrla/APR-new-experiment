from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Create the Bell state circuit
bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

# Create the circuit with ancillas
c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))

# Append the bell circuit to c, merging the two circuits without duplicating ancillas
c = c.compose(bell, inplace=False)

# Output the ancilla qubits after the composition
print(c.ancillas)