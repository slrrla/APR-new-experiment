from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1)  # CNOT gate with qubit 0 as control and qubit 1 as target
qc.ccx(0, 1, 2)  # Toffoli gate with qubits 0 and 1 as controls and qubit 2 as target
