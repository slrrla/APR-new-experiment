from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

q = QuantumRegister(2)
c_reg = ClassicalRegister(2)
a = AncillaRegister(2)

c = QuantumCircuit(q, c_reg, a)

print(c.ancillas)

# Compose rather than tensor if you need to combine circuits
combined = c.compose(bell, inplace=False)

print(combined.ancillas)
