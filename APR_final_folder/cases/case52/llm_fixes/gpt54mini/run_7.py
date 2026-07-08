from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Bell state circuit
bell = QuantumCircuit(2, name="bell")
bell.h(0)
bell.cx(0, 1)

# Base circuit with explicit registers
q = QuantumRegister(2, "q")
c_reg = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")
c = QuantumCircuit(q, c_reg, a)

print(c.ancillas)
# [AncillaQubit(AncillaRegister(2, 'a'), 0),
#  AncillaQubit(AncillaRegister(2, 'a'), 1)]

# Use compose instead of tensor(inplace=True)
# Map bell onto the quantum register qubits explicitly.
c.compose(bell, qubits=[q[0], q[1]], inplace=True)

print(c.ancillas)
# Still:
# [AncillaQubit(AncillaRegister(2, 'a'), 0),
#  AncillaQubit(AncillaRegister(2, 'a'), 1)]