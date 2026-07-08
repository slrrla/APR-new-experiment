
from qiskit import QuantumCircuit, execute
from qiskit.providers.aer import AerSimulator

n = 3
qc = QuantumCircuit(n, n, name="circuit")   # n qubits, n classical bits
qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

backend = AerSimulator(method='statevector')
result = execute(qc, backend, shots=1).result()
print("counts =", result.get_counts())
