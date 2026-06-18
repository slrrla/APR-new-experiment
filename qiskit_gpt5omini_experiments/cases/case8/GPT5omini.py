from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator  # prefer this import path

# build 3-qubit subcircuit
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)  # 3-qubit unitary

# bigger circuit with 4 qubits
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# convert to an instruction/gate before appending
qc.append(U.to_instruction(), [qae[0], reg_b[0], reg_b[1]])
# alternatively:
# qc.append(circ.to_gate(label='U'), [qae[0], reg_b[0], reg_b[1]])

uni = Operator(qc)   # now this correctly computes the 4-qubit operator
print(np.round(uni.data, 1))
qc.draw('mpl')
