
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute, Aer

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# apply X to qubit 0 (use register reference)
qc.x(q[0])

# measure explicitly by register elements (same mapping as original [1,0,2])
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# get Aer simulator and configure to use the statevector method
sim = Aer.get_backend('aer_simulator')
sim.set_options(method='statevector')

# execute and get counts
result = execute(qc, sim, shots=1).result()
print("counts =", result.get_counts())
