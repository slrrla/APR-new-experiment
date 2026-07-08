from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

q = QuantumRegister(2, "q")
cbit = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")

c = QuantumCircuit(q, cbit, a)
print(c.ancillas)

combined = c.tensor(bell, inplace=False)
print(combined.ancillas)
