
from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.i(0)          # apply identity to qubit 0
print(circuit)
