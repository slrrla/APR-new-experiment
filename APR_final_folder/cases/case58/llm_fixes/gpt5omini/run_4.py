
from qiskit import QuantumCircuit
from qiskit.providers.aer import AerSimulator
from qiskit.circuit.library import UnitaryGate
import numpy as np

diag = [1, 1, -1, 1, 1, 1, 1, 1]
U = np.diag(diag)                # explicit 8x8 diagonal unitary
qc = QuantumCircuit(3)
qc.append(UnitaryGate(U), [0, 1, 2])

backend = AerSimulator(method="unitary")   # modern Aer simulator
job = backend.run(qc)
res = job.result()
unitary = res.get_unitary(qc, decimals=3)
print(unitary)
