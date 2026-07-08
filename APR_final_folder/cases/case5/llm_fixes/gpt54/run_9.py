qc = QuantumCircuit()
qc.from_qasm_str(qasm)


qc = QuantumCircuit.from_qasm_str(qasm)


from qiskit import QuantumCircuit
from qiskit.qasm2 import dumps

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# Correct: assign the parsed circuit returned by from_qasm_str
qc = QuantumCircuit.from_qasm_str(qasm)

# Export back to OpenQASM 2
print(dumps(qc))


    from qiskit import QuantumCircuit
    

  print(qc.qasm())