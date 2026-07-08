from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1)  # Apply CNOT gate with control qubit 0 and target qubit 1
qc.ccx(0, 1, 2)  # Apply Toffoli gate with control qubits 0, 1 and target qubit 2