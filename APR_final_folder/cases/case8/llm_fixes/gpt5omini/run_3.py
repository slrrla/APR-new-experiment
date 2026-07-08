
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator
from math import pi
import numpy as np

# small 3-qubit circuit
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)

# bigger circuit with two registers
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# IMPORTANT: the qargs list is positional and must match circ.qubits order [0,1,2].
# If we want circ qubit0 -> qae[0], circ qubit1 -> reg_b[1], circ qubit2 (control) -> reg_b[0],
# we must pass qargs in that order:
qc.append(U, [qae[0], reg_b[1], reg_b[0]])

# now get the combined operator
uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')
