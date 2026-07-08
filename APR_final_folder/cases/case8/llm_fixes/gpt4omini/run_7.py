from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram

# Create a quantum circuit with 3 qubits
circ = QuantumCircuit(3)

# Apply controlled rotations
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# Convert the circuit to a unitary operator
U = circ.to_gate()

# Create a quantum register for the main circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')

# Create the main quantum circuit
qc = QuantumCircuit(qae, reg_b)

# Append the unitary operator to the main circuit
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Draw the main circuit
print(qc.draw('mpl'))