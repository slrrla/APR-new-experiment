from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Bell circuit
bell = QuantumCircuit(2, name="bell")
bell.h(0)
bell.cx(0, 1)

# Circuit with ancillas
q = QuantumRegister(2, "q")
cbit = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")
c = QuantumCircuit(q, cbit, a)

print(c.ancillas)

# Safe composition: create a new circuit rather than mutating with tensor(inplace=True)
combined = c.compose(bell, qubits=[0, 1], inplace=False)

print(combined.ancillas)