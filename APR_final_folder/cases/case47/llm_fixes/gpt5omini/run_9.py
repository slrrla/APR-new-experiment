
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# use register indices explicitly (clearer / safer)
qc.x(q[0])
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# use AerSimulator and set the simulation method to statevector
sim = AerSimulator(method='statevector')

# transpile then run
t_qc = transpile(qc, sim)
job = sim.run(t_qc, shots=1)
res = job.result()
print("counts =", res.get_counts())
