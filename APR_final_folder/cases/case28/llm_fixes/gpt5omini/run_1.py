
from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.i(0)   # use the supported identity gate method
print(circuit)
