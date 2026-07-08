from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator
import numpy as np

state = QuantumCircuit(2)
state.h(1)
state.sdg(1)
state.cz(0, 1)
state.h(1)

psi = Statevector.from_instruction(state)

Z = np.array([[1, 0], [0, -1]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
I = np.eye(2, dtype=complex)

obs = np.kron(Z, I) - 1j * np.kron(Y, I)

exp_val = psi.expectation_value(Operator(obs))
print(exp_val)
