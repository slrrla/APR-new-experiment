from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1)  # Apply a CNOT gate from qubit 0 to qubit 1
qc.ccx(0, 1, 2)  # Apply a Toffoli gate with control qubits 0 and 1, and target qubit 2