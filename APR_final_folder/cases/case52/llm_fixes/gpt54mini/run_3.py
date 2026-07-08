from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))

print(c.ancillas)

# Safer than tensor(inplace=True) for ancilla-containing circuits
new_c = c.compose(bell, inplace=False)

print(new_c.ancillas)
