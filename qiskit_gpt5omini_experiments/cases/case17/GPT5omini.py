from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute, Aer
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n, 'q')
c = ClassicalRegister(n, 'c')
qc = QuantumCircuit(q, c, name="circuit")

# set qubit 0 to |1>
qc.x(q[0])

# measure qubits into classical bits (explicitly using register elements)
# mapping [1,0,2] -> [1,0,2]
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# use AerSimulator with statevector method
sim = AerSimulator(method='statevector')

# execute (shots=1 is fine since you requested counts)
res = execute(qc, sim, shots=1).result()
print("counts =", res.get_counts())
