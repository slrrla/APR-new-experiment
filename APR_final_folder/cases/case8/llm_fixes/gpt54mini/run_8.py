from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

# Build the original 3-qubit unitary circuit directly
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

U = Operator(circ)

# Create the target circuit with the same total number of qubits
qae = QuantumRegister(1, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the unitary using a consistent qubit ordering:
# [qae[0], b[0], b[1]] corresponds to qubits 0, 1, 2 in the operator space
qc.unitary(U, [qae[0], reg_b[0], reg_b[1]], label="U")

uni = Operator(qc)

print(np.round(uni.data, 1))
print(qc.draw('mpl'))