from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.visualization import plot_histogram

# Create a circuit for the unitary operation
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# Create the quantum registers for the main circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the unitary operation using the defined circuit
qc.append(circ.to_gate(), [qae[0], reg_b[0], reg_b[1]])

# Optionally, you can visualize the circuit
print(qc.draw('mpl'))

# If you also want to see the unitary matrix of the circuit
from qiskit.quantum_info import Operator
uni = Operator(qc)
print(np.round(uni.data, 1))