from math import pi
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator

# Build the 3-qubit unitary directly on the intended qubit layout
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')

qc = QuantumCircuit(qae, reg_b)

# Use the same qubit indices consistently.
# Here we define the unitary on qubits [qae[0], reg_b[0], reg_b[1]]
qc.crz(pi/2, qae[0], reg_b[1])
qc.crz(pi/4, qae[0], reg_b[0])

uni = Operator(qc)

print(np.round(uni.data, 1))
print(qc.draw('text'))


from math import pi
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator

circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)

qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append U onto the exact 3-qubit subset in the same order as circ
qc.append(U, [qae[0], reg_b[1], reg_b[0]])

uni = Operator(qc)
print(np.round(uni.data, 1))
print(qc.draw('text'))