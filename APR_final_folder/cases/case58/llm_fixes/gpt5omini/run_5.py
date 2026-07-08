
import numpy as np
from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library import UnitaryGate

# diagonal elements for a 3-qubit diagonal gate (8 elements)
diag = np.array([1, 1, -1, 1, 1, 1, 1, 1])
U = np.diag(diag)                # explicit 8x8 unitary matrix
qc = QuantumCircuit(3)
qc.append(UnitaryGate(U), [0, 1, 2])

backend = Aer.get_backend('unitary_simulator')
job = backend.run(qc)
print(job.result().get_unitary(qc, decimals=3))
