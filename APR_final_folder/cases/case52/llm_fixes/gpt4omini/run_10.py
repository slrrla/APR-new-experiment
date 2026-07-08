from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))

# Instead of using tensor with inplace=True, we create a new circuit
combined_circuit = c.compose(bell, inplace=False)

print(combined_circuit.ancillas)  # This will now properly show the ancillas without duplication