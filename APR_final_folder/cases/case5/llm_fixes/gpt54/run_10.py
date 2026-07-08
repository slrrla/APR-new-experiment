qc = QuantumCircuit.from_qasm_str(qasm)
  

  qc = qiskit.qasm2.loads(qasm)
  

from qiskit import QuantumCircuit
from qiskit.qasm2 import dumps

qasm = """OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;"""

# Correct: capture the returned circuit
qc = QuantumCircuit.from_qasm_str(qasm)

# Serialize back to OpenQASM 2
print(dumps(qc))


  from qiskit.qasm2 import loads
  qc = loads(qasm)