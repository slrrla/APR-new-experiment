import qiskit
from qiskit import *
from qiskit import IBMQ

# Create quantum and classical registers
qr = QuantumRegister(2)
cr = ClassicalRegister(2)

# Create a quantum circuit
circuit = QuantumCircuit(qr, cr)

# Draw the circuit
# %matplotlib inline  # Uncomment if running in a Jupyter notebook for inline plotting
circuit.draw(output='mpl')

# Apply a Hadamard gate to the first qubit
circuit.h(qr[0])