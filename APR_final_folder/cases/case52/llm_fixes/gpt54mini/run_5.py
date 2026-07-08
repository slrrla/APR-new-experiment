from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

q = QuantumRegister(2)
c_reg = ClassicalRegister(2)
a = AncillaRegister(2)

c = QuantumCircuit(q, c_reg, a)

combined = c.compose(bell, qubits=[0, 1], inplace=False)

print(combined.ancillas)
