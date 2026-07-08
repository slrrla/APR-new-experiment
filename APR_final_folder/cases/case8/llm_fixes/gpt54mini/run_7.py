from math import pi
import numpy as np

from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Operator

# Build the 3-qubit unitary
circ = QuantumCircuit(3, name="U")
circ.crz(pi / 2, 2, 0)
circ.crz(pi / 4, 2, 1)
U = Operator(circ)

# Create the target circuit
qae = QuantumRegister(2, "qae")
reg_b = QuantumRegister(2, "b")
qc = QuantumCircuit(qae, reg_b)

# Apply U to the intended 3 qubits explicitly
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Get the operator of the full circuit
uni = Operator(qc)

print(np.round(uni.data, 1))
print(qc.draw("mpl"))