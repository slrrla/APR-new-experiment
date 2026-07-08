from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.qasm2 import loads

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# Properly parse QASM into a QuantumCircuit
qc = loads(qasm)

# Use a valid Aer backend if simulation is needed
backend = AerSimulator()

print(qc)
print(qc.qasm())  # For older Qiskit versions; see notes below