from qiskit import *
from qiskit.providers.aer import Aer

n = 3
q = QuantumRegister(n)
c = ClassicalRegister(n)
qc = QuantumCircuit(q, c, name="circuit")
qc.x(0)
qc.measure([1, 0, 2], [1, 0, 2])

# Use the StatevectorSimulator for statevector method
backend = Aer.get_backend('statevector_simulator')
res_SV = execute(qc, backend, shots=1).result()
print("statevector = " + str(res_SV.get_statevector()))