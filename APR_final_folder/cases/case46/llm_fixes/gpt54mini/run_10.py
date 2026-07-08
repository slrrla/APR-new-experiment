qc = QuantumCircuit.from_qasm_str(qasm)


qc = QuantumCircuit()
qc.from_qasm_str(qasm)


from qiskit import QuantumCircuit

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# Load QASM into a new circuit
qc = QuantumCircuit.from_qasm_str(qasm)

# Print the circuit's QASM representation
print(qc.qasm())


from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit import transpile

qc = QuantumCircuit.from_qasm_str(qasm)
backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc).result()