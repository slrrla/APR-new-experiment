
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# use explicit register references
qc.x(q[0])
# measure q[1] -> c[1], q[0] -> c[0], q[2] -> c[2]
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# Use AerSimulator configured to use the statevector method
sim = AerSimulator(method="statevector")

# transpile and run
tqc = transpile(qc, sim)
job = sim.run(tqc, shots=1)
res = job.result()
print("counts =", res.get_counts())
