from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import AerSimulator

qreg_q = QuantumRegister(2, 'q')
creg_c = ClassicalRegister(2, 'c')
circuit = QuantumCircuit(qreg_q, creg_c)

circuit.x(qreg_q[0])  # A = 1
# BUG: measure before applying all gates, two measures to same bit
circuit.measure(qreg_q[0], creg_c[0])
circuit.measure(qreg_q[1], creg_c[0])  # overwrites creg_c[0]
circuit.x(qreg_q[1])  # gate after measurement

backend = AerSimulator()
result = backend.run(circuit, shots=1024).result()
counts = result.get_counts()
print(counts)
