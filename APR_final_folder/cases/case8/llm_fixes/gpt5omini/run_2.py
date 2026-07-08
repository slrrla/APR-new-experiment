
from qiskit import QuantumRegister, QuantumCircuit
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

# build the 3-qubit unitary as a Gate
circ = QuantumCircuit(3, name='U3')
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U_gate = circ.to_gate()            # <- convert circuit to Gate/Instruction

# build the larger circuit and append the gate (ordering of args matches gate qubit order)
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)
qc.append(U_gate, [qae[0], reg_b[0], reg_b[1]])

# get the overall unitary
uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')
