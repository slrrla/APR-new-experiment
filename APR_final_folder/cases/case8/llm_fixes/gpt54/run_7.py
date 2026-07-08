qc.append(U,[qae[0],reg_b[0],reg_b[1]])


from math import pi
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator

# Build the intended 3-qubit unitary:
# Let qubit 0 be the control, and qubits 1 and 2 be the targets.
base = QuantumCircuit(3)
base.crz(pi / 2, 0, 1)
base.crz(pi / 4, 0, 2)
U = Operator(base)

# Create the larger circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the 3-qubit operator with the intended mapping:
# base qubit 0 -> qae[0]   (control)
# base qubit 1 -> reg_b[0]
# base qubit 2 -> reg_b[1]
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Inspect the full 4-qubit unitary
uni = Operator(qc)
print(np.round(uni.data, 3))

# Optional: draw the circuit
print(qc.draw())


from math import pi
import numpy as np
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator

# Original circuit preserved exactly
circ = QuantumCircuit(3)
circ.crz(pi / 2, 2, 0)
circ.crz(pi / 4, 2, 1)
U = Operator(circ)

qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Correct mapping if you want qae[0] to play the role of original qubit 2 (the control):
# original qubit 0 -> reg_b[0]
# original qubit 1 -> reg_b[1]
# original qubit 2 -> qae[0]
qc.append(U, [reg_b[0], reg_b[1], qae[0]])

uni = Operator(qc)
print(np.round(uni.data, 3))
print(qc.draw())


  from qiskit.quantum_info import Operator
  

  from qiskit.quantum_info.operators import Operator
  

  print(qc.draw())