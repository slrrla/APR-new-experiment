
from qiskit import QuantumCircuit, Aer
from qiskit.circuit.library import Diagonal  # kept for clarity but not required
from qiskit.circuit import UnitaryGate
import numpy as np

# diagonal elements for 3 qubits (length 2**3 = 8)
diag = [1, 1, -1, 1, 1, 1, 1, 1]

# build explicit diagonal matrix
mat = np.diag(diag)

# create a UnitaryGate from the matrix and append it
unit_gate = UnitaryGate(mat)
qc = QuantumCircuit(3)
qc.append(unit_gate, [0, 1, 2])

# run unitary simulator
backend = Aer.get_backend('unitary_simulator')
job = backend.run(qc)
print(job.result().get_unitary(qc, decimals=3))
