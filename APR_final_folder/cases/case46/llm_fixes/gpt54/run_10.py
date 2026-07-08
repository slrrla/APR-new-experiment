qc = QuantumCircuit.from_qasm_str(qasm)
  

  from qiskit_aer import Aer
  

from qiskit import QuantumCircuit
from qiskit.qasm2 import dumps

qasm = """OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;"""

# Correct: parse QASM into a new circuit object
qc = QuantumCircuit.from_qasm_str(qasm)

# Correct: export circuit back to OpenQASM 2 text
print(dumps(qc))


from qiskit import QuantumCircuit, transpile
from qiskit.qasm2 import dumps
from qiskit_aer import Aer

qasm = """OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;"""

qc = QuantumCircuit.from_qasm_str(qasm)
print(dumps(qc))

backend = Aer.get_backend("qasm_simulator")
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()
print(result.get_counts())


    from qiskit_aer import Aer