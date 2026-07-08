from qiskit import *
from qiskit.providers.aer import QasmSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

# Use QasmSimulator without backend_options for statevector
res_SV = execute(qc, QasmSimulator(), shots=1).result()
print("counts = " + str(res_SV.get_counts()))