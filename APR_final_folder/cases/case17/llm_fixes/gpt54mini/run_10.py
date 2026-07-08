qc.measure([1, 0, 2], [1, 0, 2])


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import QasmSimulator

n = 3
q = QuantumRegister(n, "q")
c = ClassicalRegister(n, "c")
qc = QuantumCircuit(q, c, name="circuit")

qc.x(q[0])

# Measure qubits into matching classical bits
qc.measure(q, c)

backend = QasmSimulator()
result = backend.run(qc, shots=1).result()

print("counts =", result.get_counts())


from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit
from qiskit_aer import QasmSimulator

n = 3
q = QuantumRegister(n, "q")
c = ClassicalRegister(n, "c")
qc = QuantumCircuit(q, c, name="circuit")

qc.x(q[0])
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

backend = QasmSimulator()
result = backend.run(qc, shots=1).result()

print("counts =", result.get_counts())


  backend = QasmSimulator()
  backend.run(circuit, shots=...)