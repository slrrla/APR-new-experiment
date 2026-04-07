import numpy as np
from qiskit import QuantumCircuit, transpile
from qiskit.quantum_info import Statevector
from qiskit_aer import AerSimulator

desired_vector = [0, 0.5, 0, 0.5, 0, 0.5, 0, 0.5]
np_vector = np.array(desired_vector)
state = Statevector(np_vector)

qc = QuantumCircuit(3)
qc.prepare_state(state, [0, 1, 2])  # FIX: prepare_state doesn't add reset

backend = AerSimulator()
qc_transpiled = transpile(qc, backend)
inverse_qc = qc_transpiled.inverse()  # Now works
print(inverse_qc)
