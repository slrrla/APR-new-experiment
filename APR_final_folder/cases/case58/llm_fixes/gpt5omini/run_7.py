
import numpy as np
from qiskit import QuantumCircuit, Aer

# diagonal elements for 3 qubits (length 2**3 = 8)
diag = np.array([1, 1, -1, 1, 1, 1, 1, 1], dtype=complex)

# create the diagonal unitary matrix explicitly
mat = np.diag(diag)

qc = QuantumCircuit(3)
# attach the explicit unitary matrix
qc.unitary(mat, [0, 1, 2])

# use the Aer unitary simulator (adjust to your Aer API/version if needed)
backend = Aer.get_backend('unitary_simulator')
job = backend.run(qc)
print(job.result().get_unitary(qc, decimals=3))
