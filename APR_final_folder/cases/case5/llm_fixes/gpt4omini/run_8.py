from qiskit import QuantumCircuit

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q[0] -> c[0];'''  # Corrected measure statement with indices

qc = QuantumCircuit()
qc.from_qasm_str(qasm)

print(qc.qasm())