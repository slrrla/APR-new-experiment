
from qiskit import *
from math import pi
import numpy as np
from qiskit.quantum_info import Operator
from qiskit.extensions import UnitaryGate   # alternative; optional

# build a 3-qubit circuit
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U_op = Operator(circ)          # 8x8 operator

# convert Operator to an Instruction (Gate) before appending
U_instr = U_op.to_instruction()            # recommended
# alternatively: U_instr = UnitaryGate(U_op.data)   # also works

qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# append the instruction (3-qubit gate) to the desired qubits
qc.append(U_instr, [qae[0], reg_b[0], reg_b[1]])

# now convert whole circuit to an Operator
uni = Operator(qc)
print(np.round(uni.data, 3))
qc.draw('mpl')
