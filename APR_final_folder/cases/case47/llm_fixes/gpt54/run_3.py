from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit_aer import QasmSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

backend = QasmSimulator(method="statevector")
tqc = transpile(qc, backend)
result = backend.run(tqc, shots=1).result()

print("counts = " + str(result.get_counts()))
