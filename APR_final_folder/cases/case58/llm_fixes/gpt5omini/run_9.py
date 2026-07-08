
import numpy as np
from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library import UnitaryGate

# diagonal entries for a 3-qubit diagonal unitary (length 8)
diag = np.array([1, 1, -1, 1, 1, 1, 1, 1], dtype=complex)
U = np.diag(diag)              # explicit 8x8 unitary matrix
uc = UnitaryGate(U)           # convert to a gate backed by the matrix

qc = QuantumCircuit(3)
qc.append(uc, [0, 1, 2])

backend = Aer.get_backend('unitary_simulator')
job = backend.run(qc)
result = job.result()
print(result.get_unitary(qc, decimals=3))
