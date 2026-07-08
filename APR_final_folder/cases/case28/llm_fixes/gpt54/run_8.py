circuit.id(qubit)


from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)
print(circuit)