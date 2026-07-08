from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info import Operator

# Create the circuit for the controlled rotations
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# Convert the circuit to an operator
U = Operator(circ)

# Create quantum registers and a new quantum circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the operator to the new circuit
qc.append(U, [qae[0], qae[1], reg_b[0], reg_b[1]])  # Correctly specify the qubits

# Create an operator from the new circuit
uni = Operator(qc)

# Print the unitary matrix and draw the circuit
print(np.round(uni.data, 1))
qc.draw('mpl')