from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Create a Bell state circuit
bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

# Create a circuit with ancillas
c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))
print(c.ancillas)

# Instead of using tensor, use compose to avoid duplication of ancilla qubits
c.compose(bell, inplace=True)
print(c.ancillas)