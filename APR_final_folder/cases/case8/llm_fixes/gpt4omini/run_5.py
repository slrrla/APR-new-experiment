from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info import Operator

# Define circuit with 3 qubits
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)  # CRZ gate between qubit 2 and qubit 0
circ.crz(pi/4, 2, 1)  # CRZ gate between qubit 2 and qubit 1

# Create unitary operator from the circuit
U = Operator(circ)

# Define quantum registers and new circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the operator U to the new circuit 
qc.append(U, [qae[0], qae[1], reg_b[0]])  # Ensure correct mapping to 3 qubits

# Create the operator from the new circuit
uni = Operator(qc)

# Output the data of the unitary
print(np.round(uni.data, 1))
qc.draw('mpl')