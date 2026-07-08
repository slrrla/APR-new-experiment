
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# Apply X to qubit 0 (use register bit)
qc.x(q[0])

# Measure using register bits in the intended mapping order
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# Use AerSimulator and run
sim = AerSimulator(method="statevector")
tqc = transpile(qc, sim)
result = sim.run(tqc, shots=1).result()

print("counts =", result.get_counts())
