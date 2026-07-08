
from qiskit import QuantumCircuit

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# create circuit by parsing the QASM string (assign the returned circuit)
qc = QuantumCircuit.from_qasm_str(qasm)

print(qc.qasm())
