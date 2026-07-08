
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# apply X to qubit 0 explicitly
qc.x(q[0])

# measure using explicit register bits (order preserved)
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# create Aer simulator (statevector method) and run
backend = AerSimulator(method="statevector")
qc_t = transpile(qc, backend)
job = backend.run(qc_t, shots=1)
res_SV = job.result()

print("counts =", res_SV.get_counts(qc))
