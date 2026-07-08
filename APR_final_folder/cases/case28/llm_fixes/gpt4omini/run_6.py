from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)  # Corrected method from iden to id
print(circuit)