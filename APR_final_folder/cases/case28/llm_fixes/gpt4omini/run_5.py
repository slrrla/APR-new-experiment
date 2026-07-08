from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)  # Correctly applying the identity gate
print(circuit)