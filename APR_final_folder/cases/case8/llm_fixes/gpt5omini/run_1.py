
from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

# build a 3-qubit circuit and its Operator
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)

# convert Operator to an Instruction/Gate
gate = U.to_instruction()   # or: from qiskit.extensions import UnitaryGate; gate = UnitaryGate(U.data)

# build target circuit and append the gate to the intended qubits
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)
qc.append(gate, [qae[0], reg_b[0], reg_b[1]])

# now you can form an Operator from qc and inspect the matrix
uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')
