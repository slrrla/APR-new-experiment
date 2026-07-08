
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute, Aer
# or: from qiskit_aer import AerSimulator
n = 3
q = QuantumRegister(n, 'q')
c = ClassicalRegister(n, 'c')
qc = QuantumCircuit(q, c, name='circuit')

# Use explicit qubit object
qc.x(q[0])

# Use explicit mapping of qubits -> classical bits
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# Use the modern Aer simulator and set the statevector method
sim = Aer.get_backend('aer_simulator')
sim.set_options(method='statevector')   # or use AerSimulator(method='statevector')

res = execute(qc, sim, shots=1).result()
print("counts =", res.get_counts())
