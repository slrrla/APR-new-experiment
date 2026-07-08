
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, transpile
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# apply X to the first qubit explicitly
qc.x(q[0])

# measure explicitly mapping q[1]->c[1], q[0]->c[0], q[2]->c[2]
# (or simply qc.measure(q, c) if you want 1-to-1 mapping in order)
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# create AerSimulator and run
sim = AerSimulator()
qc_t = transpile(qc, sim)
result = sim.run(qc_t, shots=1).result()
print("counts =", result.get_counts())
