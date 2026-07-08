from qiskit import *
from qiskit.providers.aer import Aer, AerSimulator

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)
qc.measure([0, 1, 2], [0, 1, 2])  # Corrected measurement order

# Use StatevectorSimulator for statevector execution
backend = AerSimulator(method='statevector')
res_SV = execute(qc, backend, shots=1).result()
print("counts = " + str(res_SV.get_counts()))