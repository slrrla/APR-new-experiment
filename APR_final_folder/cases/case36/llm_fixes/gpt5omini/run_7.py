
import numpy as np
from qiskit import QuantumCircuit, Aer, execute

# create a single-qubit circuit
qc = QuantumCircuit(1)

# apply X to qubit 0
qc.x(0)

# optional: insert a short delay (use integer time units)
# qc.delay(1, 0)           # uncomment if you need an idle duration

# apply RX(pi) to qubit 0
qc.rx(np.pi, 0)

# run on statevector simulator
backend = Aer.get_backend('statevector_simulator')
job = execute(qc, backend)
result = job.result()
state = result.get_statevector(qc)   # or result.get_statevector()
print(state)
