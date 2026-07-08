from qiskit import QuantumCircuit
from qiskit.qasm2 import dumps

qasm = """OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;"""

# Correct: capture the circuit returned by the parser
qc = QuantumCircuit.from_qasm_str(qasm)

# Export back to OpenQASM 2
print(dumps(qc))


from qiskit.qasm2 import loads, dumps

qasm = """OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;"""

qc = loads(qasm)
print(dumps(qc))