from qiskit import QuantumCircuit, QuantumRegister
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info import Operator
from qiskit.providers.aer import Aer
from qiskit.transpiler import transpile

# Define the first circuit
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# Get the unitary matrix from the circuit
backend = Aer.get_backend('unitary_simulator')
unitary_circ = transpile(circ, backend)
U = Operator(unitary_circ)

# Define the second circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the unitary operation
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Get the unitary matrix from the second circuit
unitary_qc = transpile(qc, backend)
uni = Operator(unitary_qc)

# Output the results
print(np.round(uni.data, 1))
qc.draw('mpl')