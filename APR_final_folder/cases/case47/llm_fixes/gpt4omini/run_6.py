from qiskit import *
from qiskit.providers.aer import *

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

# Use QasmSimulator without backend_options
res_Qasm = execute(qc, Aer.get_backend('qasm_simulator'), shots=1).result()
print("counts = " + str(res_Qasm.get_counts()))