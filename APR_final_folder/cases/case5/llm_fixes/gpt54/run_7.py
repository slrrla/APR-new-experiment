qc = QuantumCircuit.from_qasm_str(qasm)


from qiskit import QuantumCircuit
from qiskit.qasm2 import dumps

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# Parse the OpenQASM string into a new QuantumCircuit
qc = QuantumCircuit.from_qasm_str(qasm)

# Export back to OpenQASM 2
print(dumps(qc))


  from qiskit import QuantumCircuit