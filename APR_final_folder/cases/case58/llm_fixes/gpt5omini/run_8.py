
import numpy as np
import qiskit_aer
from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library import UnitaryGate

# diagonal elements for 3 qubits (length 8)
diag = np.array([1, 1, -1, 1, 1, 1, 1, 1], dtype=complex)
U = np.diag(diag)                       # full 8x8 unitary matrix
qc = QuantumCircuit(3)
qc.append(UnitaryGate(U), [0, 1, 2])   # append explicit unitary

backend = Aer.get_backend('unitary_simulator')
job = backend.run(qc)
print(job.result().get_unitary(qc, decimals=3))
