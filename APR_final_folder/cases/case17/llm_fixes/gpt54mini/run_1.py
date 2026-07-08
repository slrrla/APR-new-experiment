from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

n = 3
q = QuantumRegister(n, "q")
c = ClassicalRegister(n, "c")
qc = QuantumCircuit(q, c, name="circuit")

qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

backend = AerSimulator(method="statevector")
res = backend.run(qc, shots=1).result()

print("counts =", res.get_counts())
