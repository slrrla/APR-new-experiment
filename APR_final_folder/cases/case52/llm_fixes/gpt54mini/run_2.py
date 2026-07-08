from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

q = QuantumRegister(2, 'q')
cl = ClassicalRegister(2, 'c')
a = AncillaRegister(2, 'a')

c = QuantumCircuit(q, cl, a)

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

# Build a new circuit instead of using inplace tensor
combined = QuantumCircuit(q, cl, a)
combined.compose(bell, qubits=[0, 1], inplace=True)

print(combined.ancillas)
