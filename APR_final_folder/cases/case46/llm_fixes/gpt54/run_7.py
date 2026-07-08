qc = QuantumCircuit.from_qasm_str(qasm)
  

from qiskit import QuantumCircuit

qasm = """OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;"""

# Correct: from_qasm_str is a class method returning a new circuit
qc = QuantumCircuit.from_qasm_str(qasm)

# Print the parsed circuit
print(qc)
# or:
# print(qc.draw())


from qiskit import QuantumCircuit, transpile
from qiskit_aer import Aer

qasm = """OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;"""

qc = QuantumCircuit.from_qasm_str(qasm)

backend = Aer.get_backend("aer_simulator")
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()

print(qc)
print(result.get_counts())


  qc = QuantumCircuit.from_qasm_str(qasm)