qc.append(U, [a, b, c])


circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)


[qae[0], reg_b[0], reg_b[1]]


from math import pi
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator

# Define the 3-qubit unitary with the intended logical layout:
# qubit 0 = control, qubit 1 = target b[0], qubit 2 = target b[1]
circ = QuantumCircuit(3)
circ.crz(pi / 2, 0, 1)
circ.crz(pi / 4, 0, 2)
U = Operator(circ)

# Main circuit: 2 qae qubits + 2 b qubits
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Apply the 3-qubit operator to the intended qubits:
# control = qae[0], targets = b[0], b[1]
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Get the full 4-qubit operator
uni = Operator(qc)
print(np.round(uni.data, 3))

# Optional drawing
print(qc.draw())


from math import pi
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator

# Original subcircuit: qubit 2 controls qubits 0 and 1
circ = QuantumCircuit(3)
circ.crz(pi / 2, 2, 0)
circ.crz(pi / 4, 2, 1)
U = Operator(circ)

qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Map circ qubits [0,1,2] -> [b[0], b[1], qae[0]]
# so the control remains qae[0]
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

uni = Operator(qc)
print(np.round(uni.data, 3))

print(qc.draw())


  from qiskit.quantum_info import Operator
  

  from qiskit.quantum_info.operators import Operator
  

  print(qc.draw())