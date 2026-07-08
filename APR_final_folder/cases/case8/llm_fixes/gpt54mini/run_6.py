from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator
from math import pi
import numpy as np

# Build the 3-qubit unitary
circ = QuantumCircuit(3)
circ.crz(pi / 2, 2, 0)
circ.crz(pi / 4, 2, 1)
U = Operator(circ)

# Apply the same 3-qubit operator on an explicit 3-qubit circuit
q = QuantumRegister(3, "q")
qc = QuantumCircuit(q)
qc.append(U, [q[0], q[1], q[2]])

uni = Operator(qc)
print(np.round(uni.data, 1))

# Optional visualization
# qc.draw("mpl")


from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator
from math import pi
import numpy as np

circ = QuantumCircuit(3)
circ.crz(pi / 2, 2, 0)
circ.crz(pi / 4, 2, 1)
U = Operator(circ)

qae = QuantumRegister(1, "qae")
reg_b = QuantumRegister(2, "b")
qc = QuantumCircuit(qae, reg_b)

# Wire order must match the operator's 3-qubit ordering
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

uni = Operator(qc)
print(np.round(uni.data, 1))

# qc.draw("mpl")