from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info import Operator

# Create the initial circuit with 3 qubits
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# Obtain the unitary operator from the circuit
U = Operator(circ)

# Define the quantum registers for the final circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the operator to the new circuit using the correct qubit references
qc.append(U, [qae[0], qae[1], reg_b[0], reg_b[1]]) # Ensure that the qubit indices are valid

# Obtain the unitary operator from the new circuit
uni = Operator(qc)

# Display the unitary matrix and the circuit
print(np.round(uni.data, 1))
print(qc.draw('mpl'))