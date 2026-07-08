qc = QuantumCircuit.from_qasm_str(qasm)
  

from qiskit import QuantumCircuit

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

# Parse QASM into a new circuit
qc = QuantumCircuit.from_qasm_str(qasm)

# Print the circuit
print(qc)

# Optional: draw text form explicitly
# print(qc.draw(output="text"))


from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

qasm = '''OPENQASM 2.0;
include "qelib1.inc";
qreg q[1];
creg c[1];
measure q -> c;'''

qc = QuantumCircuit.from_qasm_str(qasm)

backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1024).result()

print(qc)
print(result.get_counts())


    from qiskit_aer import AerSimulator
    

    qc = QuantumCircuit.from_qasm_str(qasm)