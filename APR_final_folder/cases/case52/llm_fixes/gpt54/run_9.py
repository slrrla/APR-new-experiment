[a8[0], a8[1], a8[0], a8[1]]
  

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Build the Bell circuit
bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

# Main circuit with data qubits, classical bits, and ancillas
q = QuantumRegister(2, "q")
cbit = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")

c = QuantumCircuit(q, cbit, a)

print("Ancillas before merge:")
print(c.ancillas)
# Expected: [a[0], a[1]]

# Safe alternative to tensor(inplace=True):
# create a new circuit with all desired registers, then compose bell onto the target qubits
merged = QuantumCircuit(q, cbit, a)

# Map bell's 2 qubits onto the existing data register q
merged.compose(bell, qubits=[q[0], q[1]], inplace=True)

print("Ancillas after safe compose:")
print(merged.ancillas)
# Expected: [a[0], a[1]]

# If you need the original circuit content preserved, compose into c directly:
c.compose(bell, qubits=[q[0], q[1]], inplace=True)

print("Ancillas after composing into c:")
print(c.ancillas)
# Expected: [a[0], a[1]]