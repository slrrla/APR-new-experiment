
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, Aer, execute

n = 3
q = QuantumRegister(n, 'q')
c = ClassicalRegister(n, 'c')
qc = QuantumCircuit(q, c, name="circuit")

# Apply X to qubit 0
qc.x(q[0])

# Measure the intended qubits into the intended classical bits
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# Use the QASM simulator (no statevector backend option needed for counts)
backend = Aer.get_backend('qasm_simulator')
res = execute(qc, backend, shots=1).result()
print("counts =", res.get_counts())
