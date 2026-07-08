circ = QuantumCircuit(3)
circ.crz(pi/2,2,0)
circ.crz(pi/4,2,1)


U = Operator(circ)


qae = QuantumRegister(2,'qae')
reg_b = QuantumRegister(2,'b')
qc = QuantumCircuit(qae,reg_b)
qc.append(U,[qae[0],reg_b[0],reg_b[1]])


from math import pi
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator

# Define registers
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')

# Build the full circuit directly
qc = QuantumCircuit(qae, reg_b)

# If the intended control is qae[0] acting on reg_b[0] and reg_b[1]:
qc.crz(pi / 2, qae[0], reg_b[0])
qc.crz(pi / 4, qae[0], reg_b[1])

# Convert full 4-qubit circuit to operator
uni = Operator(qc)

print(np.round(uni.data, 3))
print(qc.draw())

# If you specifically want a matplotlib drawing, use:
# qc.draw('mpl')


from math import pi
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator

# 3-qubit subcircuit
sub = QuantumCircuit(3)
sub.crz(pi / 2, 2, 0)
sub.crz(pi / 4, 2, 1)
U = Operator(sub)

# 4-qubit main circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Map subcircuit qubits explicitly:
# sub qubit 0 -> reg_b[0]
# sub qubit 1 -> reg_b[1]
# sub qubit 2 -> qae[0]   (control)
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

uni = Operator(qc)

print(np.round(uni.data, 3))
print(qc.draw())


  from qiskit.quantum_info import Operator
  

  from qiskit.quantum_info.operators import Operator