from qiskit import QuantumCircuit

qasm = """OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;"""

# Parse QASM into a circuit correctly
qc = QuantumCircuit.from_qasm_str(qasm)

# Print the circuit in a version-stable way
print(qc)


from qiskit import QuantumCircuit
from qiskit.qasm2 import dumps

qasm = """OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;"""

qc = QuantumCircuit.from_qasm_str(qasm)
print(dumps(qc))