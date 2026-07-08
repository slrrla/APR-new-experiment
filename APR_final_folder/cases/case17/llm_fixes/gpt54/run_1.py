from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

n = 3
qc = QuantumCircuit(n, n, name="circuit")
qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

backend = AerSimulator(method="statevector")
result = backend.run(qc, shots=1).result()
print("counts = " + str(result.get_counts()))
