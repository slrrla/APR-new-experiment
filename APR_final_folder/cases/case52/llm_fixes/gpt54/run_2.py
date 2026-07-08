from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

q = QuantumRegister(2, "q")
cl = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")

c = QuantumCircuit(q, cl, a)
combined = QuantumCircuit(*c.qregs, *bell.qregs, *c.cregs)

combined.compose(c, inplace=True)
combined.compose(bell, qubits=combined.qubits[len(c.qubits):len(c.qubits)+len(bell.qubits)], inplace=True)

print(combined.ancillas)
