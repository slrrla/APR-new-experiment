from qiskit import *
from qiskit.providers.aer import *
n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

# Use the correct backend for measurement
res_QASM = execute(qc, Aer.get_backend('qasm_simulator'), shots=1).result()
print("counts = " + str(res_QASM.get_counts()))