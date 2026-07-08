from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Build the Bell circuit
bell = QuantumCircuit(2, name="bell")
bell.h(0)
bell.cx(0, 1)

# Build the target circuit with explicit registers
q = QuantumRegister(2, "q")
c_reg = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")
circ = QuantumCircuit(q, c_reg, a)

print(circ.ancillas)

# Safe alternative to tensor/inplace=True:
# compose the Bell circuit onto the left side without duplicating ancillas
circ = circ.compose(bell, qubits=[0, 1], inplace=False)

print(circ.ancillas)


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2, name="bell")
bell.h(0)
bell.cx(0, 1)

q = QuantumRegister(2, "q")
c_reg = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")
circ = QuantumCircuit(q, c_reg, a)

# Avoid inplace tensor in Terra 0.19.1
new_circ = circ.compose(bell, qubits=[0, 1], inplace=False)

print(new_circ.ancillas)