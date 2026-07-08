import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Operator
from qiskit.circuit.library import UnitaryGate

# Explicit 8x8 diagonal unitary
diag = np.diag([1, 1, -1, 1, 1, 1, 1, 1])

qc = QuantumCircuit(3)
qc.append(UnitaryGate(diag), [0, 1, 2])

# Get the unitary directly from the circuit
u = Operator(qc).data
print(np.round(u, 3))