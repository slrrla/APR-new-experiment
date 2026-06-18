from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.visualization import plot_histogram
from qiskit.quantum_info import Operator

# Define a quantum circuit for U with the correct number of qubits
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)
U = Operator(circ)

# Create a new quantum circuit with the appropriate registers
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the unitary operator with the correct qubit references
qc.append(circ.to_instruction(), qae[:] + reg_b[:])  # Properly add all qubits

# Get the unitary operator from the combined circuit
uni = Operator(qc)

# Output the unitary matrix and draw the circuit
print(np.round(uni.data, 1))
qc.draw('mpl')
