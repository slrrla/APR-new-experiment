from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

circ = QuantumCircuit(2, 2)
circ.x(0)
circ.x(0)
circ.x(1)
circ.measure([0, 1], [0, 1])

backend = AerSimulator()
tcirc = transpile(circ, backend)
result = backend.run(tcirc, shots=1).result()
print(result.get_counts())
