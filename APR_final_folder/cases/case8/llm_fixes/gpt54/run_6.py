qc.append(U, [qae[0], reg_b[0], reg_b[1]])


circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)


qc.append(U, [reg_b[0], reg_b[1], qae[0]])


from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

# Define the 3-qubit unitary:
# qubit 2 controls phase rotations on qubits 0 and 1
circ = QuantumCircuit(3)
circ.crz(pi / 2, 2, 0)
circ.crz(pi / 4, 2, 1)
U = Operator(circ)

# Build the larger circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Correct qubit mapping:
# original circ qubits [0,1,2] -> [b[0], b[1], qae[0]]
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

# Convert to operator and print
uni = Operator(qc)
print(np.round(uni.data, 1))

# Draw circuit
print(qc.draw())


from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.quantum_info import Operator

qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Directly express the intended action
qc.crz(pi / 2, qae[0], reg_b[0])
qc.crz(pi / 4, qae[0], reg_b[1])

uni = Operator(qc)
print(np.round(uni.data, 1))
print(qc.draw())


  from qiskit.quantum_info import Operator
  

  from qiskit.quantum_info.operators import Operator
  

  print(qc.draw())