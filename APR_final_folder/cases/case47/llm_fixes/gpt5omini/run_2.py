
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute, Aer
from qiskit.providers.aer import QasmSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# apply X to qubit 0
qc.x(q[0])

# measure qubits into classical bits (explicit register indexing)
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

backend = Aer.get_backend('qasm_simulator')
res = execute(qc, backend, shots=1).result()
print("counts =", res.get_counts())
