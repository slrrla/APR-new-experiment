
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

qc.x(q[0])
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

sim = AerSimulator(method='statevector')   # use AerSimulator and request statevector method
result = execute(qc, sim, shots=1).result()
print("counts =", result.get_counts())
