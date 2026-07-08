from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.u1(0.24, 0)   # If your Qiskit version supports u1 with qubit index as second arg
print(qc.decompose())
