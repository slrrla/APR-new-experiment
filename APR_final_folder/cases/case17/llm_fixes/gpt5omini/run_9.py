
from qiskit import Aer, execute, QuantumRegister, ClassicalRegister, QuantumCircuit

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

qc.x(q[0])
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

backend = Aer.get_backend('qasm_simulator')
result = execute(qc, backend, shots=1024).result()
print("counts =", result.get_counts())
