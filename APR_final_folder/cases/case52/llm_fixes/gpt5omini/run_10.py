
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, AncillaRegister

bell = QuantumCircuit(2)
bell.h(0)
bell.cx(0, 1)

c = QuantumCircuit(QuantumRegister(2), ClassicalRegister(2), AncillaRegister(2))
# Use non-inplace tensor and assign result back
c = c.tensor(bell)   # DO NOT use inplace=True here
# now c.ancillas will contain the expected ancilla qubits once
