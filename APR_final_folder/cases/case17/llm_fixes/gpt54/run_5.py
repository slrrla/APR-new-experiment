from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

n = 3
qc = QuantumCircuit(n, n, name="circuit")
qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

backend = AerSimulator()
backend.set_options(method="automatic")
result = backend.run(qc, shots=1).result()
print("counts =", result.get_counts())
