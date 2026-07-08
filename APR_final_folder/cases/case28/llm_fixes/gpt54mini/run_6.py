circuit.iden(0)


from qiskit import QuantumCircuit

circuit = QuantumCircuit(1)
circuit.id(0)   # or circuit.i(0) in some versions
print(circuit)