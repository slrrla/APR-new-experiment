from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

q = QuantumRegister(2, "q")
a = AncillaRegister(2, "a")
cbit = ClassicalRegister(2, "c")

c = QuantumCircuit(q, cbit, a)
print(c.ancillas)

combined_q = QuantumRegister(2, "bell_q")
combined = QuantumCircuit(combined_q, q, cbit, a)

combined.compose(bell, qubits=combined_q, inplace=True)
combined.compose(c, qubits=list(q) + list(a), clbits=cbit, inplace=True)

print(combined.ancillas)
