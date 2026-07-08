from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info import Operator

# Define the initial circuit with proper unitary operations
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# Create the unitary operator from the circuit
U = circ.to_gate()

# Create quantum registers
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')

# Create a new quantum circuit and append the unitary
qc = QuantumCircuit(qae, reg_b)
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Convert the quantum circuit to an operator
uni = Operator(qc)
print(np.round(uni.data, 1))

# Draw the quantum circuit
qc.draw('mpl')