from qiskit import QuantumCircuit

qc = QuantumCircuit(3)
qc.cx(0, 1)  # Correctly applied CNOT gate
qc.ccx(0, 1, 2)  # Correctly applied Toffoli gate