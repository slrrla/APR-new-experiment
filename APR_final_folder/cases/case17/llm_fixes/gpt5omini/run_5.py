
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# use explicit register elements
qc.x(q[0])
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# use AerSimulator and select the statevector method
backend = AerSimulator()
backend.set_options(method="statevector")

res = execute(qc, backend, shots=1).result()
print("counts =", res.get_counts())
