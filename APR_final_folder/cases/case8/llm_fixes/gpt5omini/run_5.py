
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator
from qiskit.circuit.library import UnitaryGate
from math import pi
import numpy as np

# build the 3-qubit circuit and its Operator
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)

# target circuit with its registers
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# convert Operator to an instruction/gate before appending
# Option A: use Operator.to_instruction()
qc.append(U.to_instruction(), [qae[0], reg_b[0], reg_b[1]])

# Option B: or build a UnitaryGate from the operator matrix
# qc.append(UnitaryGate(U.data, label='U'), [qae[0], reg_b[0], reg_b[1]])

# get the combined operator
uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')
