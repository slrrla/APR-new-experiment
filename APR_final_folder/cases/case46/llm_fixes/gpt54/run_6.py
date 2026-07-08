qc = QuantumCircuit.from_qasm_str(qasm)
  

from qiskit import QuantumCircuit
from qiskit import qasm2

qasm = """OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;"""

# Parse QASM into a QuantumCircuit
qc = QuantumCircuit.from_qasm_str(qasm)

# Print the circuit as OpenQASM 2
print(qasm2.dumps(qc))


    from qiskit_aer import Aer