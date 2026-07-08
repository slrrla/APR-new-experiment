from qiskit import QuantumCircuit

# Create a quantum circuit with 1 qubit and 1 classical bit
qc = QuantumCircuit(1, 1)

# Create the QASM string
qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q[0] -> c[0];'''  # Note that the measurement targets are changed to specific indices

# Load the QASM string into the circuit
qc.from_qasm_str(qasm)

print(qc.qasm())