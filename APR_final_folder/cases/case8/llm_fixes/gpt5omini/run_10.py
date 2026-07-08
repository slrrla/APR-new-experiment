
from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

# source 3-qubit circuit: control is circ qubit 2, targets 0 and 1
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)  # control=2, target=0
circ.crz(pi/4, 2, 1)  # control=2, target=1
U = Operator(circ)

# target circuit: we want circ qubit 2 -> qae[0]
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Provide qubits in the same order as circ qubit indices:
# circ qubit 0 -> reg_b[0],  circ qubit 1 -> reg_b[1], circ qubit 2 -> qae[0]
qc.append(U.to_instruction(), [reg_b[0], reg_b[1], qae[0]])

uni = Operator(qc)
print(np.round(uni.data, 3))
qc.draw('mpl')
