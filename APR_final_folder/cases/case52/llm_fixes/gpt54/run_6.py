print(c.ancillas)


c.tensor(bell, inplace=True)


[a0, a1, a0, a1]


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

# Build the Bell circuit
bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

# Build the circuit with ancillas
q = QuantumRegister(2, "q")
cbit = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")
c = QuantumCircuit(q, cbit, a)

print("Before tensor:")
print(c.ancillas)

# Avoid inplace=True because it corrupts ancilla bookkeeping in Terra 0.19.1
combined = c.tensor(bell, inplace=False)

print("After tensor:")
print(combined.ancillas)

# Optional sanity checks
assert len(combined.ancillas) == 2, "Ancilla list should not be duplicated"
assert combined.ancillas == list(a), "Ancillas should match the original ancilla register"


from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

q = QuantumRegister(2, "q")
cbit = ClassicalRegister(2, "c")
a = AncillaRegister(2, "a")
c = QuantumCircuit(q, cbit, a)

c = c.tensor(bell, inplace=False)

print(c.ancillas)
assert len(c.ancillas) == 2