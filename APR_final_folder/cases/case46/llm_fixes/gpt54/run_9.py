qc = QuantumCircuit.from_qasm_str(qasm)
  

  from qiskit.qasm2 import dumps
  print(dumps(qc))
  

from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.qasm2 import dumps

backend = Aer.get_backend("qasm_simulator")

qasm = """OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;"""

# Parse QASM into a circuit
qc = QuantumCircuit.from_qasm_str(qasm)

# Print the circuit as OpenQASM 2
print(dumps(qc))