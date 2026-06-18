from qiskit import QuantumCircuit, Aer, execute
import numpy as np

qc = QuantumCircuit(1)          # one qubit
qc.x(0)                        # apply X
# If you really need a timing element, use delay (unit must be provided). Many simulators ignore timing.
# qc.delay(1, 0, unit='s')
qc.rx(np.pi, 0)                # apply RX(pi)

backend = Aer.get_backend('statevector_simulator')
job = execute(qc, backend)
result = job.result()
state = result.get_statevector(qc)   # returns the statevector
print(state)
