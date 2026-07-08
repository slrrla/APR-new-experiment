from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)   # or circuit.i(0) depending on Qiskit version
print(circuit)