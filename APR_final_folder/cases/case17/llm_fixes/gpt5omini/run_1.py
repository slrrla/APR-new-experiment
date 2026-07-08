
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# Apply X to qubit 0
qc.x(q[0])

# Measure qubits into corresponding classical bits (explicit references)
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# Use AerSimulator with the statevector method
sim = AerSimulator(method="statevector")
res_SV = execute(qc, sim, shots=1).result()
print("counts =", res_SV.get_counts())
