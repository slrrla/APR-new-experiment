
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister, transpile
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

# Use AerSimulator with the statevector method
sim = AerSimulator(method='statevector')

# Transpile for the chosen backend and run
qc_t = transpile(qc, sim)
job = sim.run(qc_t, shots=1)
res = job.result()

print("counts =", res.get_counts())
