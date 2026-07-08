
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))
print(c.ancillas)

# Do NOT call tensor(..., inplace=True). Instead use the returned circuit.
c = c.tensor(bell)   # returns a new circuit with proper register handling
print(c.ancillas)
