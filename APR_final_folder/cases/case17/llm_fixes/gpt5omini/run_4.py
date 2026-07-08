
from qiskit import QuantumRegister, ClassicalRegister, QuantumCircuit, execute
from qiskit.providers.aer import AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")

# apply X to qubit 0 explicitly
qc.x(q[0])

# measure explicitly mapping qubits to classical bits
qc.measure([q[1], q[0], q[2]], [c[1], c[0], c[2]])

# use AerSimulator configured for statevector method
sim = AerSimulator(method="statevector")

# execute and get counts
res_SV = execute(qc, sim, shots=1).result()
print("counts =", res_SV.get_counts())
