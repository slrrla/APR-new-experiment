from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1)  # CNOT from qubit 0 to qubit 1
qc.ccx(0, 1, 2)  # Toffoli gate with controls at qubit 0 and 1, and target at qubit 2