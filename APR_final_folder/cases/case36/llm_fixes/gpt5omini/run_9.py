
from qiskit import QuantumCircuit, Aer, execute
import numpy as np

# build circuit on one qubit
qc = QuantumCircuit(1)
qc.x(0)
# insert a delay of 1 microsecond on qubit 0 (unit specified)
qc.delay(1e-6, 0, unit='s')
qc.rx(3.1416, 0)

# run statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(qc, backend)
result = job.result()
state = result.get_statevector(qc)

# print rounded statevector
print(np.round(state, 3))
