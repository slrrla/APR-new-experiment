from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))
print(c.ancillas)

# Safe workaround: avoid inplace=True with tensor on Terra 0.19.1
c2 = c.tensor(bell)
print(c2.ancillas)
