from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

n = 3
q = QuantumRegister(n, "q")
c = ClassicalRegister(n, "c")
qc = QuantumCircuit(q, c, name="circuit")

qc.x(q[0])
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1).result()

print("counts =", result.get_counts())