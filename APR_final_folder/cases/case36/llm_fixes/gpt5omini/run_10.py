
from qiskit import QuantumCircuit, Aer, execute
import numpy as np

qc = QuantumCircuit(1)
qc.x(0)                      # apply X to qubit 0
# If you intended a time delay, use delay (and specify unit). For statevector simulator this is unnecessary:
# qc.delay(1e-6, 0, unit='s')
qc.rx(3.1416, 0)             # rotate qubit 0 by ~pi

backend = Aer.get_backend('statevector_simulator')
job = execute(qc, backend)
result = job.result()
state = result.get_statevector(qc)   # returns the statevector as a numpy array
print(np.round(state, 3))
