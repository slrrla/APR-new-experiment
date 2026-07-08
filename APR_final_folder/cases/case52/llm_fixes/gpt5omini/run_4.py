
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))
# Use the non-inplace form so no ancilla duplication occurs:
c = c.tensor(bell)   # returns a new circuit; no duplicated ancillas
print(c.ancillas)
