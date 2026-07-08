from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)  # Correct method to apply the identity operation
print(circuit)