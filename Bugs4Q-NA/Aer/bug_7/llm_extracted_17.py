from qiskit import *
from qiskit.providers.aer import Aer

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

# Using QasmSimulator correctly without backend options
res = execute(qc, Aer.get_backend('qasm_simulator'), shots=1).result()
print("counts = " + str(res.get_counts()))