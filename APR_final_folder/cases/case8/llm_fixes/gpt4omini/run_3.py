from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info import Operator

# Create a circuit with 3 qubits
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)  # Controlled-RZ gate
circ.crz(pi/4, 2, 1)  # Controlled-RZ gate

# Create a unitary operator from the circuit
U = Operator(circ)

# Create quantum registers and a new quantum circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Apply the unitary operator to the correct qubits
qc.append(U.to_matrix(), [qae[0], reg_b[0], reg_b[1]])

# Print the unitary operator as a matrix
uni = Operator(qc)
print(np.round(uni.data, 1))

# Draw the quantum circuit
qc.draw('mpl')