from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info import Operator

# Define the circuit with controlled rotations
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# Convert the circuit to an operator
U = Operator(circ)

# Create quantum registers
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append U to the main circuit with the correct qubit mapping
qc.append(U, [qae[0], qae[1], reg_b[0]])  # Note: U operates on the first two qubits of qae and reg_b[0]

# Convert the main circuit to an operator
uni = Operator(qc)

# Output the matrix representation of the operator
print(np.round(uni.data, 1))

# Draw the quantum circuit
qc.draw('mpl')