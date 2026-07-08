from math import pi
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator

# Define the qubits in the same logical order you want to use later:
# [qae[0], reg_b[0], reg_b[1]]
u_circ = QuantumCircuit(3)
# qae[0] will be qubit 0 in this operator
# reg_b[0] will be qubit 1
# reg_b[1] will be qubit 2

# If the intention is that qae[0] controls rotations on the two b qubits:
u_circ.crz(pi/2, 0, 1)
u_circ.crz(pi/4, 0, 2)

U = Operator(u_circ)

qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

qc.append(U, [qae[0], reg_b[0], reg_b[1]])

uni = Operator(qc)
print(np.round(uni.data, 1))
print(qc.draw())
