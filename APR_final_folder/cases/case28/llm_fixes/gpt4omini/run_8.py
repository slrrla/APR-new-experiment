from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)  # Use 'id' instead of 'iden'
print(circuit)