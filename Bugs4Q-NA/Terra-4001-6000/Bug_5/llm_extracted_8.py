from qiskit import QuantumCircuit, QuantumRegister, Aer, transpile
from math import pi
import numpy as np
from qiskit.visualization import plot_bloch_multivector, plot_histogram
from qiskit.quantum_info import Operator

# Create the circuit with controlled rotations
circ = QuantumCircuit(3)
circ.crz(pi/2, 2, 0)
circ.crz(pi/4, 2, 1)

# Compile the circuit to get the unitary representation
backend = Aer.get_backend('unitary_simulator')
compiled_circuit = transpile(circ, backend)
unitary = backend.run(compiled_circuit).result().get_unitary(compiled_circuit)

# Convert the unitary matrix to an Operator
U = Operator(unitary)

# Now construct the main circuit
qae = QuantumRegister(2, 'qae')
reg_b = QuantumRegister(2, 'b')
qc = QuantumCircuit(qae, reg_b)

# Append the unitary operator
qc.append(U, [qae[0], reg_b[0], reg_b[1]])

# Create an Operator from the modified quantum circuit
uni = Operator(qc)
print(np.round(uni.data, 1))
qc.draw('mpl')