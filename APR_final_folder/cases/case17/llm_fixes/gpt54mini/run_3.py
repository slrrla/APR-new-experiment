from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit_aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

backend = AerSimulator()
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1).result()

print("counts =", result.get_counts())
