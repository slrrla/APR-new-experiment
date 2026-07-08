from qiskit import QuantumCircuit

qc = QuantumCircuit(1)
qc.rx(1.0, 0)   # e^{-i (0.5 X)} up to the standard Pauli-rotation convention
inst = qc.to_instruction()
