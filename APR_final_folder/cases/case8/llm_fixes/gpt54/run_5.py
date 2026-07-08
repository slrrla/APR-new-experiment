from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)

qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Map circ qubits [0,1,2] -> [reg_b[0], reg_b[1], qae[0]]
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

uni = Operator(qc)
print(np.round(uni.data, 1))

# If needed in a notebook/script with matplotlib support:
# qc.draw('mpl')
print(qc.draw())
