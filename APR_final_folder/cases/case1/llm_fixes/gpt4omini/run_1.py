from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1)  # CNOT gate from qubit 0 to qubit 1
qc.ccx(0, 1, 2)  # Toffoli gate with control qubits 0 and 1, target qubit 2