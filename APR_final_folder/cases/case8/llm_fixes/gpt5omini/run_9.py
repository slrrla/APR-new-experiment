
from qiskit import *
from math import pi
import numpy as np
from qiskit.quantum_info.operators import Operator

# build 3-qubit circuit
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# convert the circuit into a Gate/Instruction
U_gate = circ.to_gate(label='U')   # or circ.to_instruction()

# build the larger circuit with two registers
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the 3-qubit gate; the list order maps to circ qubit indices [0,1,2]
qc.append(U_gate, [qae[0], reg_b[0], reg_b[1]])

# get the operator of the composed circuit and print
uni = Operator(qc)
print(np.round(uni.data, 1))

qc.draw('mpl')
