from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator
from math import pi
import numpy as np

# Build the 3-qubit unitary
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)

# 4-qubit circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Apply the 3-qubit operator to a chosen 3-qubit subsystem
qc.unitary(U, [qae[0], reg_b[0], reg_b[1]], label='U')

uni = Operator(qc)
print(np.round(uni.data, 1))
print(qc.draw())
