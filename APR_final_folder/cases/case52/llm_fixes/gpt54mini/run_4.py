from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

q = QuantumRegister(2)
c_reg = ClassicalRegister(2)
a = AncillaRegister(2)

c = QuantumCircuit(q, c_reg, a)

# Prefer creating a new circuit rather than in-place tensoring
c = c.tensor(bell)

print(c.ancillas)
