from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Build the Bell circuit
bell = QuantumCircuit(2, name="bell")
bell.h(0)
bell.cx(0, 1)

# Create the target circuit
q = QuantumRegister(2, "q")
c = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")
circ = QuantumCircuit(q, c, a)

print(circ.ancillas)
# [AncillaQubit(AncillaRegister(2, 'a'), 0),
#  AncillaQubit(AncillaRegister(2, 'a'), 1)]

# Compose instead of tensoring in-place
# If you want bell appended to the existing circuit, map its qubits explicitly.
circ = circ.compose(bell, qubits=[q[0], q[1]], inplace=False)

print(circ.ancillas)
# [AncillaQubit(AncillaRegister(2, 'a'), 0),
#  AncillaQubit(AncillaRegister(2, 'a'), 1)]


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2, name="bell")
bell.h(0)
bell.cx(0, 1)

q = QuantumRegister(2, "q")
c = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")
circ = QuantumCircuit(q, c, a)

new_circ = QuantumCircuit(q, c, a)
new_circ.compose(circ, inplace=True)
new_circ.compose(bell, qubits=[q[0], q[1]], inplace=True)

print(new_circ.ancillas)