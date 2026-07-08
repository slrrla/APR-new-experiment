from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit_aer import AerSimulator

n = 3
q = QuantumRegister(n, "q")
c = ClassicalRegister(n, "c")
qc = QuantumCircuit(q, c, name="circuit")

qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

backend = AerSimulator(method="automatic")
result = backend.run(qc, shots=1).result()

print("counts =", result.get_counts())


from qiskit import QuantumCircuit, QuantumRegister
from qiskit_aer import AerSimulator

n = 3
q = QuantumRegister(n, "q")
qc = QuantumCircuit(q, name="circuit")

qc.x(0)

backend = AerSimulator(method="statevector")
result = backend.run(qc).result()
statevector = result.get_statevector()

print(statevector)