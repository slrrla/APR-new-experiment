c.tensor(bell, inplace=True)
  

  [a0, a1, a0, a1]
  

from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Original bell circuit
bell = QuantumCircuit(2, name="bell")
bell.h(0)
bell.cx(0, 1)

# Circuit with ancillas
q = QuantumRegister(2, "q")
cbit = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")
c = QuantumCircuit(q, cbit, a)

print("Before combine:")
print(c.ancillas)

# Safe fix: explicitly create a new circuit and compose both parts
# tensor(c, bell) means c ⊗ bell, so place c's qubits first, then bell's qubits.
bell_q = QuantumRegister(2, "bell_q")
combined = QuantumCircuit(q, bell_q, cbit, a)

# Rebuild c content onto its own wires
combined.compose(c, qubits=[combined.qubits[0], combined.qubits[1],
                            combined.qubits[4], combined.qubits[5]], inplace=True)

# Compose bell onto the new bell wires
combined.compose(bell, qubits=[combined.qubits[2], combined.qubits[3]], inplace=True)

print("After safe combine:")
print(combined.ancillas)

# Optional sanity check
assert len(combined.ancillas) == 2
assert combined.ancillas[0] == a[0]
assert combined.ancillas[1] == a[1]