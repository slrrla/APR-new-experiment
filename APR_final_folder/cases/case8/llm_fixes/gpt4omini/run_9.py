from qiskit import *
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info import Operator

# Create the first circuit with controlled rotations
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# Get the unitary matrix of the circuit
U = circ.to_gate()

# Create quantum registers and a new circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the unitary operator as a gate
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Get the operator from the new circuit
uni = qc.to_gate()

# Print the unitary matrix data
print(np.round(uni.to_matrix(), 1))

# Draw the circuit
qc.draw('mpl')