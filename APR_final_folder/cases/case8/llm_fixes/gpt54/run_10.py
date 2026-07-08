qc.append(U,[qae[0],reg_b[0],reg_b[1]])


circ = QuantumCircuit(3)
circ.crz(pi/2,2,0)
circ.crz(pi/4,2,1)
U = Operator(circ)


qc.append(U, [reg_b[0], reg_b[1], qae[0]])


from math import pi
import numpy as np
import matplotlib.pyplot as plt

from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator

# Build the 3-qubit unitary:
# original qubit order in this circuit is [0, 1, 2]
# with qubit 2 as the control for both CRZ gates
circ = QuantumCircuit(3)
circ.crz(pi / 2, 2, 0)
circ.crz(pi / 4, 2, 1)
U = Operator(circ)

# Target circuit with named registers
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Correct positional mapping of U's qubits:
# U qubit 0 -> b[0]
# U qubit 1 -> b[1]
# U qubit 2 -> qae[0]
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

uni = Operator(qc)
print(np.round(uni.data, 1))

# Draw the circuit
fig = qc.draw('mpl')
plt.show()


from math import pi
import numpy as np
import matplotlib.pyplot as plt

from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator

qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Directly express the intended logic:
# control = qae[0], targets = b[0], b[1]
qc.crz(pi / 2, qae[0], reg_b[0])
qc.crz(pi / 4, qae[0], reg_b[1])

uni = Operator(qc)
print(np.round(uni.data, 1))

fig = qc.draw('mpl')
plt.show()


  from qiskit.quantum_info import Operator
  

  from qiskit.quantum_info.operators import Operator