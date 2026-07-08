from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

# Create the main circuit with ancillas
c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))
print(c.ancillas)

# Combining circuits without in-place modification
c = c.compose(bell, inplace=False)
print(c.ancillas)