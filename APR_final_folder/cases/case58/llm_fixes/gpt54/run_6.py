import numpy as np
from qiskit import QuantumCircuit
from qiskit_aer import Aer
from qiskit.circuit.library import UnitaryGate

# Explicit diagonal unitary matrix
diag = [1, 1, -1, 1, 1, 1, 1, 1]
U = np.diag(diag)

qc = QuantumCircuit(3)
qc.append(UnitaryGate(U, label="diag"), [0, 1, 2])

backend = Aer.get_backend("unitary_simulator")
job = backend.run(qc)
result = job.result()

print(result.get_unitary(qc, decimals=3))


  from qiskit_aer import Aer